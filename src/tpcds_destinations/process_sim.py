"""Simulated sessions in the vocabulary of real exploration logs, and analysts driven by the
process model fitted to those logs.

`query_data_predictor.exploration_logs` turns real logs into actions (add,
drop, tune, pivot, jump, lookup, group, view, backtrack, switch, restart,
browse, stop) with annotations (result size, selectivity change, progress to
the session's last state). This module does the same for sessions from the
benchmark's analysts, so the fitted process model can be compared with them:

    python -m tpcds_destinations.process_sim baseline --output artifacts/<dir> \\
        --seeds 0 1 2 3 4 5 6 7 8 9 --families G1 G2 G3 G4 null

Dev seeds only. `baseline` writes steps.parquet, with one `dataset` per family
(`sim_G1`, ...), using the generator settings of the reported runs (beta-hat 3.87,
p_back 0.35, p_typo 0.04, max 40 steps).

**Process-model analysts (GP).** `query_data_predictor.process_model` fits
strategies x modes to the real logs. A GP analyst draws a strategy and a
starting mode from one source's profile, then at every step draws the next
mode and an action from the model (given its last action and the size of its
last result on this database) and a progress label (closer, same, farther).
The action is realised on the planted database: among the concrete moves of
that kind (which atom to add, which threshold to move, which earlier state to
return to, ...) it takes one whose change in distance to its target matches
the label. The session ends when the model emits `stop`, or when the analyst
reaches its target (as in G1).

**Rationality dial** (`--rationality`, beta). By default (None) a directed session's move
follows the model's progress label, as above. With a number beta it ignores the label and
takes a feasible move of the drawn kind with probability proportional to
exp(-beta * delta), where delta is the move's change in distance to the target: beta 0
moves at random (only the arrival stop knows the target), `inf` takes a move that gets
closest (uniform among ties). It weighs every feasible move of that kind (the label-following
choice samples 200 when there are more). The action type still comes from the model, and
undirected sessions are unchanged.

A directed session's target is a plant cut to a depth drawn from the depths
of the profile's real destinations (the number of predicates in a directed
session's last filtered state): the plant's context predicates first, then its
pattern's. With `--depth full` targets are whole plants, as in G1-G4.

With `--arm` (whole, shallow-1, shallow-2, shallow; see shallow.py) targets are
never cut: `whole` pursues the narrow databases' whole plants, and the shallow
arms pursue the two-predicate plants of shallow databases, starting inside the
plant's context (one predicate to go) or from nothing (two to go). `--depths`
reads the depth distribution from a JSON file instead of the fitted sessions.

Whether a session has a target comes from the logs too: a real session is
called directed when it approached where it ended (closer minus farther
steps, over both) more than 90% of the benchmark's random walks of similar
length approach theirs. Each strategy's share of directed sessions is the
probability that a GP session of that strategy pursues a plant. Undirected
sessions have no target; their "closer" moves follow the data instead (an
atom with high lift in the current result).

    python -m tpcds_destinations.process_sim generate --model <fit>/model.json \
        --sessions <fit>/sessions.csv --null <fit>/sim_sessions.csv --profile react_ida \
        --output artifacts/<dir> --seeds 0 1 2
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import dataclasses
import logging
import math
from pathlib import Path
import sys

import json

import numpy as np
import pandas as pd

from query_data_predictor.exploration_logs import RawSession, RawStep, State, _size_bin, annotate
from query_data_predictor.process_model import ACT, ACTIONS, SIZE_IN, ProcessModel
from query_data_predictor.react_ida_gonogo import Atom
from .backend import open_db
from .data import build
from .plant import PlantConfig
from .shallow import ARMS, ShallowConfig, build_shallow
from .policies import POLICIES, Env
from .schema import BY_NAME
from .trajectories import ARRIVAL, GenConfig, SimSession, Simulator, Step, block_targets
from . import dials as dialmod

BASELINE_GEN = dict(beta=3.87, p_back=0.35, p_typo=0.04, max_steps=40, tau=10.0)
TABLE = frozenset({'facts'})


# Result sizes are binned as if the fact view had this many rows, so that a selective
# description on TPC-DS lands in the same size bin as a selective query in the logs.
SCALE_ROWS = 10_000
# The coarse action types the benchmark's methods read, per process-model action.
COARSE = {'add': 'filter', 'tune': 'filter', 'pivot': 'filter', 'jump': 'filter', 'lookup': 'filter',
          'restart': 'filter', 'drop': 'relax', 'group': 'group', 'browse': 'group',
          'backtrack': 'back', 'switch': 'back', 'view': 'back', 'collect': 'back'}
PROGRESS = ['closer', 'same', 'farther']
INFEASIBLE = ('redraw', 'skip', 'end', 'feasible')
DIAL_SALT = 7919  # the dials' own random stream (ProcessAnalyst._run_dials)


def scaled_rows(backend, atoms) -> float:
    return backend.count(tuple(atoms)) / backend.n * SCALE_ROWS


def to_raw(sess: SimSession, backend, dataset: str, scale: bool = False) -> RawSession:
    """A simulated session as a log session: one state per step, with its row count (scaled to
    SCALE_ROWS when `scale`). Steps that say what they were (GP) keep that action."""
    raw = RawSession(dataset, sess.session_id, sess.session_id)
    for st in sess.steps:
        atoms = frozenset(st.filters)
        if st.typo:
            rows = 0.0
        else:
            rows = scaled_rows(backend, atoms) if scale else float(backend.count(tuple(st.filters)))
        kind = st.kind if st.kind in ('lookup', 'collect', 'view', 'browse', 'switch', 'backtrack') else ''
        raw.steps.append(RawStep(State(TABLE, atoms, tuple(st.grouping), rows=rows), action=kind))
    return raw


class ProcessAnalyst:
    """Sessions from a fitted process model, realised on a planted database (see the module doc)."""

    def __init__(self, model: ProcessModel, profile: int, sim: Simulator, backend, max_steps: int = 60,
                 infeasible: str = 'redraw', rationality: float | None = None, dials: dict | None = None,
                 plants=None):
        """`infeasible`: what happens when the drawn action has no concrete move here.
        'redraw' (v1): draw another action, up to 20 times, then end the session.
        'skip': the step happens without changing the state (read as a `view`), and the
        model's chain goes on from the drawn action. 'end': the session ends.
        Both v2 modes also let `backtrack` and `switch` return to any earlier display
        (filters and grouping), not only to earlier filter states, as the logs read them.
        `rationality`: None follows the progress label; a number beta >= 0 (or inf) chooses a
        directed session's move with p proportional to exp(-beta * delta distance) (module doc).
        `dials`: settings of the behaviour dials (dials.py; None: GP v2); `plants`: the goals a
        switching or adopting analyst can take up (the database's plants)."""
        assert infeasible in INFEASIBLE, infeasible
        self.dials = dialmod.Dials.from_settings(dials)
        self.plants = list(plants) if plants is not None else []
        assert rationality is None or rationality >= 0, rationality
        self.rationality = None if rationality is None else float(rationality)
        self.m, self.profile, self.sim, self.b = model, profile, sim, backend
        self.max_steps = max_steps
        self.infeasible = infeasible
        self.last: dict = {}  # counts of the last session (see run)
        self.numeric = {f for f in sim.by_field if BY_NAME[f].numeric}
        support = {a: backend.global_counts.get(a, 0) for f in sim.fields for a in sim.by_field[f]}
        self.selective = sorted((a for a, k in support.items() if k > 0), key=lambda a: (support[a], str(a)))

    def first_state(self, rng) -> int:
        return int(rng.choice(self.m.n, p=self.m.pi[self.profile]))

    def strategy(self, state: int) -> int:
        return state // self.m.k

    # ---- concrete moves of each kind: list of (new state, grouping, field)
    def _moves(self, kind, state, grouping, history, target, rng, displays=None):
        sim = self.sim
        out = []
        free = [f for f in sim.fields if f not in state]
        if kind == 'add':
            for f in free:
                out += [({**state, f: a}, None, f) for a in sim.by_field[f]]
            for f, t in target.items():  # the snowflake atom only completes an otherwise reached target
                if f not in state and BY_NAME[f].depth >= 2 and all(state.get(g) == u for g, u in target.items() if g != f):
                    out.append(({**state, f: t}, None, f))
        elif kind == 'lookup':
            pinned = [a for a in self.selective if a.field not in state][:20]
            out = [({**state, a.field: a}, None, a.field) for a in pinned]
        elif kind == 'drop':
            out = [({g: a for g, a in state.items() if g != f}, None, f) for f in state]
        elif kind == 'tune':
            for f, a in state.items():
                if f in self.numeric:
                    out += [({**state, f: b}, None, f) for b in sim.by_field.get(f, []) if b.op == a.op and b != a]
        elif kind == 'pivot':
            for f, a in state.items():
                if f not in self.numeric:
                    out += [({**state, f: b}, None, f) for b in sim.by_field.get(f, []) if b != a]
        elif kind == 'jump':
            for _ in range(30):
                s = dict(state)
                changed = []
                for _ in range(int(rng.integers(2, 4))):
                    u = rng.random()
                    if s and u < 0.3:
                        f = sorted(s)[rng.integers(len(s))]
                        s.pop(f)
                    else:
                        opts = [f for f in sim.fields if f not in changed]
                        f = opts[rng.integers(len(opts))]
                        s[f] = sim.by_field[f][rng.integers(len(sim.by_field[f]))]
                    changed.append(f)
                out.append((s, None, changed[0]))
        elif kind == 'restart':
            for f in sim.fields:
                if f not in state:
                    out += [({f: a}, None, f) for a in sim.by_field[f]]
        elif kind == 'browse':
            out = [({}, f, f) for f in sim.fields if f != grouping]
        elif kind == 'group':
            out = [(dict(state), f, f) for f in sim.fields if f not in state and f != grouping]
        elif kind in ('backtrack', 'switch') and displays is not None:
            # GP v2: back to an earlier display (filters and grouping), as the logs read a backtrack
            here = (frozenset(state.items()), grouping)
            seen = []
            for d in displays:
                if d != here and d not in seen:
                    seen.append(d)
            if kind == 'switch':
                seen = [d for d in seen if not {f for f, _ in d[0]} & set(state)] or seen
            out = [(dict(d[0]), d[1], None) for d in seen]
        elif kind in ('backtrack', 'switch'):
            seen = []
            for h in history[:-1]:
                if h != state and h not in seen:
                    seen.append(h)
            if kind == 'switch':
                seen = [h for h in seen if not set(h) & set(state)] or seen
            out = [(dict(h), None, None) for h in seen]
        elif kind in ('view', 'collect'):
            out = [(dict(state), grouping, None)]
        return out

    def _choose(self, moves, label, state, grouping, target, rng):
        if self.rationality is not None and target:  # every feasible move counts, not a sample of 200
            d0 = self.sim._distance(state, grouping, target)
            delta = np.array([self.sim._distance(s, g, target) - d0 for s, g, _ in moves], dtype=float)
            if math.isinf(self.rationality):
                idx = np.flatnonzero(delta == delta.min())
                return moves[idx[rng.integers(len(idx))]]
            w = np.exp(-self.rationality * (delta - delta.min()))
            return moves[rng.choice(len(moves), p=w / w.sum())]
        if len(moves) > 200:
            moves = [moves[i] for i in rng.choice(len(moves), size=200, replace=False)]
        if target:
            d0 = self.sim._distance(state, grouping, target)
            delta = np.array([self.sim._distance(s, g, target) - d0 for s, g, _ in moves])
            classes = {'closer': delta < 0, 'same': delta == 0, 'farther': delta > 0}
            order = {'closer': ['closer', 'same', 'farther'], 'same': ['same', 'closer', 'farther'],
                     'farther': ['farther', 'same', 'closer']}[label]
            for c in order:
                idx = np.flatnonzero(classes[c])
                if len(idx):
                    return moves[idx[rng.integers(len(idx))]]
        if label == 'closer' and self.sim.env is not None:  # no target: follow the data
            lift = self.sim.env.log_lift(state)
            score = np.array([max((lift.get(a, -5.0) for f, a in s.items() if state.get(f) != a), default=-5.0)
                              for s, _, _ in moves])
            p = np.exp(1.5 * (score - score.max()))
            return moves[rng.choice(len(moves), p=p / p.sum())]
        return moves[rng.integers(len(moves))]

    def run(self, session_id: str, plant, z: int, seed_parts, start=()) -> SimSession:
        """One session toward `plant` (None: undirected), starting with the predicates `start`."""
        if self.dials is not None:
            return self._run_dials(session_id, plant, z, seed_parts, start)
        rng = np.random.default_rng(list(seed_parts))
        m = self.m
        target = {a.field: a for a in plant.atoms} if plant else {}
        state: dict[str, Atom] = {a.field: a for a in start}
        grouping = None
        history = [dict(state)]
        displays = [(frozenset(state.items()), None)] if self.infeasible != 'redraw' else None
        steps = [Step('start', None, tuple(state.values()), (), kind='start')]
        arrival = None
        prev, prev_size = ACT['start'], SIZE_IN.index(_size_bin(SCALE_ROWS))
        progress = m.emit.get('progress')
        length = m.draw_length(self.profile, z, rng)  # semi-Markov: steps counting the first; None: `stop`
        budget = self.max_steps if length is None else min(self.max_steps, length - 1)
        self.last = dict(infeasible=0, skipped=0, ended_infeasible=False, stopped=False,
                         capped=length is not None and length - 1 > self.max_steps)
        for _ in range(budget):
            z, a = m.step(self.profile, z, prev_size, prev, rng)
            kind = ACTIONS[a]
            if kind == 'stop':
                self.last['stopped'] = True
                break
            moves = self._moves(kind, state, grouping, history, target, rng, displays)
            if not moves:
                self.last['infeasible'] += 1
            if not moves and self.infeasible == 'feasible':  # draw among the kinds that have a move here
                kind, moves = self._feasible(z, prev_size, prev, kind, state, grouping, history, target, rng,
                                             displays)
                if kind == 'stop':
                    self.last['stopped'] = True
                    break
            if not moves and self.infeasible == 'skip':  # the step happens, the state does not change
                self.last['skipped'] += 1
                steps.append(Step(COARSE['view'], None, tuple(state.values()), (grouping,) if grouping else (),
                                  kind='view'))
                prev = ACT[kind]
                continue
            if not moves and self.infeasible == 'end':
                self.last['ended_infeasible'] = True
                break
            tries = 0
            while not moves and tries < 20:  # this kind of move is impossible here: draw another action
                p = m.act[m.emode[z], prev_size, prev].copy()
                p[[ACT['start'], ACT[kind]]] = 0
                kind = ACTIONS[rng.choice(len(ACTIONS), p=p / p.sum())]
                if kind == 'stop':
                    break
                moves = self._moves(kind, state, grouping, history, target, rng)
                tries += 1
            if kind == 'stop' or not moves:
                self.last['ended_infeasible'] = not moves and kind != 'stop'
                break
            label = PROGRESS[rng.choice(3, p=progress[m.emode[z]])] if progress is not None else 'same'
            new, g, f = self._choose(moves, label, state, grouping, target, rng)
            state, grouping = new, g
            if COARSE[kind] != 'group' and kind not in ('view', 'collect'):
                history.append(dict(state))
            if displays is not None and kind not in ('view', 'collect'):
                displays.append((frozenset(state.items()), grouping))
            steps.append(Step(COARSE[kind], f, tuple(state.values()), (grouping,) if grouping else (), kind=kind))
            prev, prev_size = ACT[kind], SIZE_IN.index(_size_bin(scaled_rows(self.b, state.values())))
            if plant is not None and self.sim._distance(state, None, target) <= 1:
                if self.sim.jaccard([tuple(state.values())], tuple(plant.atoms))[0] >= ARRIVAL:
                    arrival = len(steps) - 1
                    break
        else:
            self.last['capped'] = self.last['capped'] or length is None
        endpoint = next(s.filters for s in reversed(steps))
        return SimSession(session_id, plant, steps, arrival, endpoint)


    def _feasible(self, z, prev_size, prev, kind, state, grouping, history, target, rng, displays,
                  no_stop: bool = False):
        """`infeasible='feasible'`: the drawn kind has no move here, so draw again from the model's
        action distribution restricted to the kinds not yet found infeasible, until one has a move
        (rejection sampling from the distribution conditioned on feasibility). Returns (kind, moves);
        ('stop', []) if `stop` is drawn; ('view', ...) if no kind is feasible."""
        m = self.m
        tried = {ACT['start'], ACT[kind]}
        if no_stop:
            tried.add(ACT['stop'])
        self.last['redrawn'] = self.last.get('redrawn', 0) + 1
        while True:
            p = m.act[m.emode[z], prev_size, prev].copy()
            p[sorted(tried)] = 0
            if p.sum() <= 0:
                return 'view', [(dict(state), grouping, None)]
            k = ACTIONS[rng.choice(len(ACTIONS), p=p / p.sum())]
            if k == 'stop':
                return 'stop', []
            moves = self._moves(k, state, grouping, history, target, rng, displays)
            if moves:
                return k, moves
            tried.add(ACT[k])

    # ---- behaviour dials (dials.py)
    def _gain(self, state, active) -> float:
        """g(t): row Jaccard of the state with the active goal; without a goal, the best lift
        among the result's atoms as 1 - 1/lift (0 when nothing is over-represented)."""
        if active is not None:
            return float(self.sim.jaccard([tuple(state.values())], tuple(active.atoms))[0])
        if self.sim.env is None:
            return 0.0
        lift = self.sim.env.log_lift(state)
        return float(1.0 - math.exp(-max(0.0, max(lift.values(), default=0.0))))

    def _run_dials(self, session_id: str, plant, z: int, seed_parts, start=()) -> SimSession:
        """`run` with the behaviour dials. The model's chain and the move choices use the same
        random stream as `run`; the dials draw from their own (DIAL_SALT), so dials at their
        neutral ends reproduce `run` exactly. Order within a step: an anomaly at the current
        display (its response may replace the model's action), the step, arrival, gain, the
        stop rule, the budget, then a goal switch."""
        D = self.dials
        rng = np.random.default_rng(list(seed_parts))
        drng = np.random.default_rng(list(seed_parts) + [DIAL_SALT])
        m = self.m
        state: dict[str, Atom] = {a.field: a for a in start}
        plants = self.plants or ([plant] if plant is not None else [])
        track = dialmod.Track(plants, D.goal.initial(plant, plants, drng), None)

        def nearest():
            if not track.goals:
                return None
            return min(track.goals, key=lambda p: dialmod.distance(state, p))
        track.active = nearest()
        active = track.active
        target = {a.field: a for a in active.atoms} if active else {}
        goals = [(0, active)] if active is not None else []
        events: list = []
        grouping = None
        history = [dict(state)]
        displays = [(frozenset(state.items()), None)] if self.infeasible != 'redraw' else None
        steps = [Step('start', None, tuple(state.values()), (), kind='start',
                      goal=active.plant_id if active else None, scale=D.budget.scale(0))]
        arrival = satisfied = None
        end = ''
        prev, prev_size = ACT['start'], SIZE_IN.index(_size_bin(SCALE_ROWS))
        progress = m.emit.get('progress')
        length = m.draw_length(self.profile, z, rng)
        replace = D.replaces_model
        budget = self.max_steps if (length is None or replace) else min(self.max_steps, length - 1)
        D.stop.reset(self.max_steps)
        D.budget.reset()
        self.last = dict(infeasible=0, skipped=0, ended_infeasible=False, stopped=False,
                         capped=length is not None and length - 1 > self.max_steps and not replace,
                         noticed=0, adopted=0, switches=0, replicated=0, investigated=0)
        if D.needs_gain:
            track.best = self._gain(state, active)
        best_dist = dialmod.distance(state, active) if active is not None else math.inf

        def set_goal(new, t, why):
            nonlocal active, target, best_dist
            if active is not None and new.plant_id == active.plant_id:
                return
            if active is not None and why != 'nearest':
                track.goals = [new if p.plant_id == active.plant_id else p for p in track.goals]
            elif why != 'nearest':
                track.goals = [new] + track.goals
            track.active = active = new
            target = {a.field: a for a in new.atoms}
            goals.append((t, new))
            best_dist = dialmod.distance(state, new)
            if D.needs_gain:
                track.best = self._gain(state, new)
            D.stop.goal_changed()

        for _ in range(budget):
            t = len(steps)  # the step about to be taken
            ev = []
            forced = None
            det = D.anomaly.detect(track, state, self.sim.env, drng)
            if det is not None:
                an, resp = det
                ev += [f'noticed:{an.key}', f'{resp}:{an.key}']
                self.last['noticed'] += 1
                if resp == 'adopt':
                    self.last['adopted'] += 1
                    set_goal(an.plant, t - 1, 'adopt')
                elif resp == 'replicate':
                    self.last['replicated'] += 1
                    forced = ('view', dict(state), grouping, None)
                elif resp == 'investigate':
                    self.last['investigated'] += 1
                    changed = [f for f in set(state) | set(an.move) if state.get(f) != an.move.get(f)]
                    f0 = sorted(changed)[0] if changed else None
                    kind_ = 'drop' if len(an.move) < len(state) else ('pivot' if f0 in state else 'add')
                    forced = (kind_, dict(an.move), None, f0)
                for e in ev:
                    events.append((t, *e.split(':', 1)))
            if forced is not None:
                kind, new, g, f = forced
            else:
                z, a = m.step(self.profile, z, prev_size, prev, rng)
                kind = ACTIONS[a]
                if kind == 'stop' and replace:  # the stop rule or budget decides when to stop
                    p = m.act[m.emode[z], prev_size, prev].copy()
                    p[[ACT['start'], ACT['stop']]] = 0
                    if p.sum() <= 0:
                        end = 'stop'
                        break
                    kind = ACTIONS[rng.choice(len(ACTIONS), p=p / p.sum())]
                if kind == 'stop':
                    self.last['stopped'] = True
                    end = 'stop'
                    break
                moves = self._moves(kind, state, grouping, history, target, rng, displays)
                if not moves:
                    self.last['infeasible'] += 1
                if not moves and self.infeasible == 'feasible':
                    kind, moves = self._feasible(z, prev_size, prev, kind, state, grouping, history, target, rng,
                                                 displays, no_stop=replace)
                    if kind == 'stop':
                        self.last['stopped'] = True
                        end = 'stop'
                        break
                if not moves and self.infeasible == 'skip':
                    self.last['skipped'] += 1
                    drawn = ACT[kind]
                    kind, moves = 'view', [(dict(state), grouping, None)]
                    skipped = True
                else:
                    skipped = False
                if not moves and self.infeasible == 'end':
                    self.last['ended_infeasible'] = True
                    end = 'infeasible'
                    break
                tries = 0
                while not moves and tries < 20:
                    p = m.act[m.emode[z], prev_size, prev].copy()
                    p[[ACT['start'], ACT[kind]]] = 0
                    if replace:
                        p[ACT['stop']] = 0
                    kind = ACTIONS[rng.choice(len(ACTIONS), p=p / p.sum())]
                    if kind == 'stop':
                        break
                    moves = self._moves(kind, state, grouping, history, target, rng)
                    tries += 1
                if kind == 'stop' or not moves:
                    self.last['ended_infeasible'] = not moves and kind != 'stop'
                    end = 'infeasible' if not moves else 'stop'
                    break
                if skipped:  # as `run`: the step happens, the state does not change, no label is drawn
                    new, g, f = dict(state), grouping, None
                else:
                    label = PROGRESS[rng.choice(3, p=progress[m.emode[z]])] if progress is not None else 'same'
                    new, g, f = self._choose(moves, label, state, grouping, target, rng)
            state, grouping = new, g
            if COARSE[kind] != 'group' and kind not in ('view', 'collect'):
                history.append(dict(state))
            if displays is not None and kind not in ('view', 'collect'):
                displays.append((frozenset(state.items()), grouping))
            scale = D.budget.scale(track.n_gains)
            steps.append(Step(COARSE[kind], f, tuple(state.values()), (grouping,) if grouping else (), kind=kind,
                              goal=active.plant_id if active else None, events=tuple(ev), scale=scale))
            rows = scaled_rows(self.b, state.values())
            if forced is None and skipped:
                prev = drawn  # `run` goes on from the drawn action after a skipped step
            else:
                prev, prev_size = ACT[kind], SIZE_IN.index(_size_bin(rows * scale if scale is not None else rows))
            track.t = t
            if len(track.goals) > 1:  # concurrent goals: pursue the nearest
                near = nearest()
                if near.plant_id != active.plant_id:
                    set_goal(near, t, 'nearest')
            if active is not None and self.sim._distance(state, None, target) <= 1:
                if self.sim.jaccard([tuple(state.values())], tuple(active.atoms))[0] >= ARRIVAL:
                    arrival, end = t, 'arrival'
                    break
            gained = False
            gval = 0.0
            if D.needs_gain:
                gval = self._gain(state, active)
                gained = gval > track.best + 1e-12
                if gained:
                    track.best, track.n_gains = gval, track.n_gains + 1
            if D.stop.update(track, gval, gained):
                satisfied, end = t, 'satisfied'
                events.append((t, 'satisfied', str(gval)))
                break
            if D.budget.exhausted(t, track.n_gains):
                end = 'budget'
                events.append((t, 'budget', str(track.n_gains)))
                break
            subgoal = False
            if active is not None:
                d = dialmod.distance(state, active)
                subgoal, best_dist = d < best_dist, min(best_dist, d)
            new_goal = D.goal.after_step(track, state, subgoal, drng)
            if new_goal is not None:
                set_goal(new_goal, t, 'switch')
                self.last['switches'] += 1
                events.append((t, 'switch', new_goal.plant_id))
                steps[-1] = dataclasses.replace(steps[-1], events=steps[-1].events + (f'switch:{new_goal.plant_id}',))
        else:
            end = 'cap' if (length is None or replace or length - 1 > self.max_steps) else 'length'
            self.last['capped'] = self.last['capped'] or length is None
        endpoint = next(s.filters for s in reversed(steps))
        return SimSession(session_id, plant, steps, arrival, endpoint, goals=goals, satisfied_at=satisfied,
                          events=events, end=end)


def directed_shares(sessions: pd.DataFrame, null: pd.DataFrame, n_strategies: int, profile: str | None = None,
                    quantile: float = 0.9, min_weight: float = 10.0) -> tuple[np.ndarray, pd.DataFrame]:
    """Per strategy, the posterior-weighted share of real sessions that approach their endpoint
    more than `quantile` of the random walks of similar length (sessions without progress
    annotations are left out). With `profile`, the shares are those of that source's sessions,
    except for strategies it barely uses (posterior weight under min_weight), which take the
    share over all sources."""
    edges = [0, 4, 8, 16, 32, 10 ** 9]
    null = null[null.dataset == 'sim_null'].dropna(subset=['approach'])
    null = null.assign(bucket=pd.cut(null.steps, edges, labels=False))
    thr = null.groupby('bucket').approach.quantile(quantile)
    s = sessions.dropna(subset=['approach']).copy()
    s['bucket'] = pd.cut(s.steps, edges, labels=False)
    s['threshold'] = s.bucket.map(thr).fillna(thr.max())
    s['directed'] = s.approach > s.threshold
    def share(x, j):
        return (x[f'p{j}'] * x.directed).sum() / max(x[f'p{j}'].sum(), 1e-9)
    mine = s[s.dataset == profile] if profile else s
    shares = np.array([share(mine, j) if mine[f'p{j}'].sum() >= min_weight else share(s, j)
                       for j in range(n_strategies)])
    return shares, s


def depth_distribution(scored: pd.DataFrame, profile: str, max_depth: int = 6) -> list[float]:
    """P(depth = 1..max_depth) of the profile's directed real sessions' destinations."""
    d = scored[(scored.dataset == profile) & scored.directed & (scored.final_atoms > 0)].final_atoms
    counts = np.bincount(np.minimum(d.astype(int), max_depth), minlength=max_depth + 1)[1:].astype(float)
    if counts.sum() == 0:
        counts[:] = 1.0
    return (counts / counts.sum()).tolist()


def cut(plant, depth: int | None):
    """The plant's first `depth` predicates (context first) as a target; the whole plant for None."""
    if depth is None or depth >= len(plant.atoms):
        return plant
    ctx = plant.context[:depth]
    return dataclasses.replace(plant, plant_id=f'{plant.plant_id}@{depth}', context=ctx,
                               pattern=plant.pattern[:depth - len(ctx)])


def load_depths(path: Path, profile: str, key: str = 'depths_all') -> list[float]:
    """A depth distribution P(depth = 1, 2, ...) from JSON: a list, {profile: list},
    {profile: {'depth_distribution': list}}, or the directedness output
    (`query_data_predictor.directedness`, {'sources': {profile: {key: list}}})."""
    d = json.loads(Path(path).read_text())
    if isinstance(d, dict):
        d = d.get('sources', d)[profile]
    if isinstance(d, dict):
        d = d[key] if key in d else d['depth_distribution']
    d = np.asarray(d, dtype=float)
    return (d / d.sum()).tolist()


def depths_for(scored: pd.DataFrame, profile: str, depth: str, arm: str | None, depths_file: Path | None):
    """The depth distribution a GP run uses (None: whole plants, for the legacy cut targets)."""
    if depths_file is not None:
        return load_depths(depths_file, profile)
    if arm is None and depth != 'profile':
        return None
    return depth_distribution(scored, profile)


def start_and_target(plants, k: int, rng, arm: str | None, depths, directed: bool):
    """(start predicates, target) of one session in an arm; k counts the targets drawn so far.
    Legacy (arm None): a plant cut to a drawn depth, starting from nothing."""
    if arm is None:
        if not directed:
            return (), None
        depth = None if depths is None else 1 + int(rng.choice(len(depths), p=depths))
        return (), cut(plants[k % len(plants)], depth)
    plant = plants[k % len(plants)] if directed else plants[int(rng.integers(len(plants)))]
    if arm == 'whole' or arm == 'shallow-2':
        inside = False
    elif arm == 'shallow-1':
        inside = True
    else:  # shallow: one predicate to go with the profile's share of one-predicate destinations
        inside = rng.random() < (depths[0] if depths else 0.5)
    return (tuple(plant.context) if inside else ()), (plant if directed else None)


# GP v2: which length model each profile's per-source fit uses (process-model-length.md). The
# semi-Markov length fixes the length checks where the geometric stop failed them; elsewhere the
# geometric stop fits the steps better and already passes them.
LENGTH_MODEL = {'esw': 'semimarkov', 'apd': 'semimarkov', 'sqlshare': 'semimarkov',
                'react_ida': 'geometric', 'trivago': 'geometric', 'rda': 'geometric'}


# GP v2 step caps: the real log's 99th-percentile session length (steps, counting the first;
# exploration-logs-v2), and never below v1's 60, so the cap cuts at most 1% of real sessions.
STEP_CAP = {'react_ida': 60, 'sqlshare': 60, 'rda': 60, 'trivago': 60, 'esw': 157, 'apd': 431,
            'literature': 60}  # literature: the v1 cap (dials.py literature base model)


def profile_model(profile: str, geometric_dir: Path, semimarkov_dir: Path) -> Path:
    """The per-source model a GP v2 profile runs: model-<profile>.json from the fit its length
    model calls for (LENGTH_MODEL)."""
    fit = semimarkov_dir if LENGTH_MODEL[profile] == 'semimarkov' else geometric_dir
    return Path(fit) / f'model-{profile}.json'


def gp_settings(model_path: Path, profile: str, fit_dir: Path | None, depth: str = 'profile', arm: str | None = None,
                depths_file: Path | None = None, directed_share: float | None = None, n_sessions: int | None = None,
                max_steps: int | None = None, depths_key: str = 'depths_all', infeasible: str | None = None,
                rationality: float | None = None, dials: dict | None = None, strategy: int | None = None) -> dict:
    """The GP family's generator settings, for run.py: the model, the profile, the directed share
    of each strategy, the arm and the distribution of target depths (None: whole plants).

    With `directed_share`, every strategy pursues a target with that probability (the swept
    setting of GP v2); without it, the shares come from the v1 approach-index rule on the
    fitted sessions in `fit_dir`. `n_sessions` (sessions per block) and `max_steps` default
    to v1's (plants plus nulls, 60). `rationality` is the beta of directed move choice
    (ProcessAnalyst; None: follow the progress label). `dials` are the behaviour dials (dials.py;
    None or empty: GP v2), recorded as `process_dials` only when set; `strategy` makes every
    session use that strategy (the theorist and experimenter presets)."""
    spec = json.loads(Path(model_path).read_text())
    if directed_share is None:
        shares, scored = directed_shares(pd.read_csv(Path(fit_dir) / 'sessions.csv'),
                                         pd.read_csv(Path(fit_dir) / 'sim_sessions.csv'), spec['strategies'], profile)
        depths = depths_for(scored, profile, depth, arm, depths_file)
    else:
        shares = np.full(spec['strategies'], float(directed_share))
        depths = load_depths(depths_file, profile, depths_key) if depths_file is not None else None
    out = dict(process_model=str(model_path), process_profile=profile, process_shares=shares.tolist(),
               process_depths=depths)
    if arm is not None:
        out['process_arm'] = arm
    if n_sessions is not None:
        out['process_n'] = n_sessions
    if max_steps is not None:
        out['process_max_steps'] = max_steps
    if infeasible is not None:
        out['process_infeasible'] = infeasible
    if rationality is not None:
        out['process_rationality'] = float(rationality)
    if dialmod.normalise(dials) is not None:
        out['process_dials'] = dialmod.normalise(dials)
    if strategy is not None:
        out['process_strategy'] = int(strategy)
    return out


def first_state(analyst, rng, strategy: int | None) -> int:
    """A session's first model state; with `strategy`, drawn from that strategy's states only."""
    if strategy is None:
        return analyst.first_state(rng)
    m = analyst.m
    p = np.zeros(m.n)
    sl = slice(strategy * m.k, (strategy + 1) * m.k)
    p[sl] = m.pi[analyst.profile][sl]
    p = p / p.sum() if p.sum() > 0 else np.where(np.arange(m.n) // m.k == strategy, 1.0 / m.k, 0.0)
    return int(rng.choice(m.n, p=p))


def gp_block(backend, scorer, seed: int, sharing: str, n_null: int, process: dict) -> tuple:
    """A block of GP sessions for run.py: as many sessions as plants plus n_null. A session's
    strategy decides whether it has a target; targets are the block's plants in order."""
    spec = json.loads(Path(process['process_model']).read_text())
    model = ProcessModel.from_json(spec)
    profile = spec['datasets'].index(process['process_profile'])
    sim = Simulator(backend.atoms, scorer.jaccard, seed, env=Env(backend))
    analyst = ProcessAnalyst(model, profile, sim, backend, process.get('process_max_steps', 60),
                             process.get('process_infeasible', 'redraw'), process.get('process_rationality'),
                             process.get('process_dials'), scorer.plants)
    strategy = process.get('process_strategy')
    plants = block_targets(scorer.plants, sharing, 0, [seed, sum(map(ord, sharing)), 1])
    rng = np.random.default_rng([seed, sum(map(ord, sharing)), 29])
    out, next_plant = [], 0
    depths, arm = process.get('process_depths'), process.get('process_arm')
    for i in range(process.get('process_n') or len(plants) + n_null):
        z = first_state(analyst, rng, strategy)
        directed = rng.random() < process['process_shares'][analyst.strategy(z)]
        start, plant = start_and_target(plants, next_plant, rng, arm, depths, directed)
        next_plant += directed
        out.append(analyst.run(f'{i:02d}', plant, z, [seed, 31, sum(map(ord, sharing)), i], start))
    return tuple(out)


def _generate_block(job) -> tuple[list[RawSession], list[dict]]:
    db_dir, seed, model_json, profile, shares, depths, n_sessions, max_steps, arm, infeasible, rationality = job[:11]
    dials, strategy = job[11:13] if len(job) > 11 else (None, None)
    model = ProcessModel.from_json(json.loads(model_json))
    backend, scorer = open_db(db_dir)
    sim = Simulator(backend.atoms, scorer.jaccard, seed, env=Env(backend))
    analyst = ProcessAnalyst(model, profile, sim, backend, max_steps, infeasible or 'redraw', rationality, dials,
                             scorer.plants)
    plants = block_targets(scorer.plants, 'unique', 0, [seed, 7, 2])
    rng = np.random.default_rng([seed, 19])
    raws, labels = [], []
    next_plant = 0
    for i in range(n_sessions):
        z = first_state(analyst, rng, strategy)
        st = analyst.strategy(z)
        directed = rng.random() < shares[st]
        start, plant = start_and_target(plants, next_plant, rng, arm, depths, directed)
        next_plant += directed
        sess = analyst.run(f'{seed}-GP-{i:03d}', plant, z, [seed, 23, i], start)
        raws.append(to_raw(sess, backend, 'gp', scale=True))
        lab = dict(session=sess.session_id, seed=seed, strategy=st, directed=plant is not None,
                   plant=plant.plant_id if plant else None, kind=plant.kind if plant else None,
                   depth=len(plant.atoms) if plant else None, **({'start_atoms': len(start)} if arm else {}),
                   steps=len(sess.steps) - 1, arrival=sess.arrival, endpoint_atoms=len(sess.endpoint),
                   endpoint_valid=bool(sess.endpoint) and scorer.valid(sess.endpoint),
                   **({f'n_{k}': v for k, v in analyst.last.items()} if infeasible else {}))
        if analyst.dials is not None:
            lab.update(n_goals=len(sess.goals), final_goal=sess.goals[-1][1].plant_id if sess.goals else None,
                       adopted=any(e[1] == 'adopt' for e in sess.events), satisfied_at=sess.satisfied_at,
                       end=sess.end)
        if plant is not None:
            target = {a.field: a for a in plant.atoms}
            lab['start_distance'] = sim._distance({a.field: a for a in start}, None, target)
            lab['best_distance'] = min(sim._distance({a.field: a for a in st_.filters}, None, target)
                                       for st_ in sess.steps)
            lab['end_distance'] = sim._distance({a.field: a for a in sess.endpoint}, None, target)
            lab['endpoint_jaccard'] = scorer.jaccard([tuple(sess.endpoint)], tuple(plant.atoms))[0] \
                if sess.endpoint else 0.0
        labels.append(lab)
    return raws, labels


def _baseline_block(job) -> list[RawSession]:
    db_dir, seed, family = job
    backend, scorer = open_db(db_dir)
    plants = scorer.plants
    env = Env(backend) if family in POLICIES else None
    gen = GenConfig(**{**BASELINE_GEN, 'family': 'G1' if family == 'null' else family})
    sim = Simulator(backend.atoms, scorer.jaccard, seed, env=env)
    targets = [None] * len(plants) if family == 'null' else block_targets(plants, 'unique', 0, [seed, 7, 1])
    out = []
    for i, p in enumerate(targets):
        s = sim.run(f'{seed}-{family}-{i:02d}', p, gen, [seed, sum(map(ord, family)), 11, i])
        out.append(to_raw(s, backend, f'sim_{family}'))
    return out


def generate(args) -> int:
    dialmod.apply_preset(args, prefix='')
    if args.model is None or args.profile is None:
        print('--model and --profile are needed (or a --preset that sets them)', file=sys.stderr)
        return 1
    if any(s >= 100 for s in args.seeds) and not (args.prereg and args.prereg.exists()):
        print('dev seeds only (0-99), unless --prereg names the frozen pre-registration', file=sys.stderr)
        return 1
    if args.output.exists():
        print(f'{args.output} exists; refusing to overwrite', file=sys.stderr)
        return 1
    spec = json.loads(args.model.read_text())
    model = ProcessModel.from_json(spec)
    profile = spec['datasets'].index(args.profile)
    if args.directed_share is None:
        if args.sessions is None or args.null is None:
            print('--sessions and --null are needed without --directed-share', file=sys.stderr)
            return 1
        shares, scored = directed_shares(pd.read_csv(args.sessions), pd.read_csv(args.null), model.s, args.profile)
        depths = depths_for(scored, args.profile, args.depth, args.arm, args.depths)
    else:
        shares = np.full(model.s, args.directed_share)
        scored = pd.DataFrame(columns=['dataset', 'directed'])
        depths = load_depths(args.depths, args.profile, args.depths_key) if args.depths else None
    if args.arm and args.arm.startswith('shallow'):
        dirs = {s: str(build_shallow(args.sf, s, ShallowConfig(), args.shallow_root)) for s in args.seeds}
    else:
        dirs = {s: str(build(args.sf, s, PlantConfig.for_view('narrow'), args.data_root)) for s in args.seeds}
    dial_settings = dialmod.normalise(dialmod.settings_from_args(args, prefix=''))
    jobs = [(dirs[s], s, args.model.read_text(), profile, shares, depths, args.per_seed, args.max_steps, args.arm,
             args.infeasible, args.rationality) + ((dial_settings, args.strategy) if dial_settings is not None
                                                   or args.strategy is not None else ()) for s in args.seeds]
    raws, labels = [], []
    with ProcessPoolExecutor(min(args.workers, len(jobs))) as ex:
        for r, lab in ex.map(_generate_block, jobs):
            raws += r
            labels += lab
    args.output.mkdir(parents=True)
    steps = annotate(raws)
    steps.to_parquet(args.output / 'steps.parquet', index=False)
    labels = pd.DataFrame(labels)
    labels.to_csv(args.output / 'labels.csv', index=False)
    real = scored[scored.dataset == args.profile]
    summary = dict(profile=args.profile, model=str(args.model), seeds=args.seeds, per_seed=args.per_seed,
                   **({'arm': args.arm, 'depths_file': str(args.depths) if args.depths else None} if args.arm
                      or args.depths else {}),
                   **({'directed_share': args.directed_share, 'length_model': model.length_model}
                      if args.directed_share is not None else {}),
                   **({'infeasible': args.infeasible, 'max_steps': args.max_steps} if args.infeasible else {}),
                   **({'rationality': args.rationality} if args.rationality is not None else {}),
                   **({'dials': dial_settings, 'dials_label': dialmod.label(dial_settings)}
                      if dial_settings is not None else {}),
                   **({'strategy': args.strategy} if args.strategy is not None else {}),
                   directed_share_by_strategy=shares.round(3).tolist(), depth_distribution=depths,
                   strategy_mix=model.pi[profile].reshape(model.s, model.k).sum(1).round(3).tolist(),
                   real_directed=float(real.directed.mean()) if len(real) else None,
                   generated_directed=float(labels.directed.mean()),
                   arrival_rate=float(labels[labels.directed].arrival.notna().mean()) if labels.directed.any() else None,
                   steps_median=float(labels.steps.median()),
                   **({'arrival_by_start': labels[labels.directed].groupby('start_atoms').arrival.apply(
                       lambda a: round(float(a.notna().mean()), 3)).to_dict()} if args.arm and labels.directed.any()
                      else {}),
                   arrival_by_depth=labels[labels.directed].groupby('depth').arrival.apply(
                       lambda a: round(float(a.notna().mean()), 3)).to_dict() if labels.directed.any() else None,
                   endpoint_valid=labels.groupby('directed').endpoint_valid.mean().round(3).to_dict(),
                   directed_progress=labels[labels.directed][['start_distance', 'best_distance', 'end_distance',
                                                              'endpoint_jaccard']].mean().round(3).to_dict()
                   if labels.directed.any() else None)
    (args.output / 'summary.json').write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))
    print(pd.crosstab(steps.dataset, steps.action, normalize='index').round(3).to_string())
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('baseline')
    b.add_argument('--output', type=Path, required=True)
    b.add_argument('--seeds', type=int, nargs='+', default=list(range(10)))
    b.add_argument('--families', nargs='+', default=['G1', 'G2', 'G3', 'G4', 'null'])
    b.add_argument('--sf', type=float, default=1.0)
    b.add_argument('--data-root', type=Path, default=Path('data/tpcds_dest'))
    b.add_argument('--workers', type=int, default=16)
    gp = sub.add_parser('generate')
    gp.add_argument('--output', type=Path, required=True)
    gp.add_argument('--model', type=Path, help='model.json from process_model (required unless a preset names one)')
    gp.add_argument('--sessions', type=Path, help='sessions.csv from process_model (v1 directed shares)')
    gp.add_argument('--null', type=Path, help='sim_sessions.csv from process_model (v1 directed shares)')
    gp.add_argument('--directed-share', type=float,
                    help='every strategy pursues a target with this probability (GP v2), instead of the v1 rule')
    gp.add_argument('--depths-key', default='depths_all', help='key of the depth distribution in --depths')
    gp.add_argument('--infeasible', choices=INFEASIBLE,
                    help="an action with no move: v1 redraws (default); 'skip' or 'end' (GP v2, see ProcessAnalyst)")
    gp.add_argument('--rationality', type=float,
                    help='beta of directed move choice, p ~ exp(-beta * delta distance); 0, inf allowed '
                         '(default: follow the progress label, GP v2)')
    dialmod.add_arguments(gp, prefix='--')
    gp.add_argument('--strategy', type=int, help='every session uses this strategy (presets theorist, experimenter)')
    gp.add_argument('--prereg', type=Path, help='the frozen pre-registration a held-out run (seeds 100+) follows')
    gp.add_argument('--profile', help='the source whose strategy mix to use (required unless a preset names one)')
    gp.add_argument('--per-seed', type=int, default=200)
    gp.add_argument('--max-steps', type=int, default=60)
    gp.add_argument('--depth', choices=['profile', 'full'], default='profile', help='target depth (see module doc)')
    gp.add_argument('--arm', choices=ARMS, help='whole or shallow plants (shallow.py); overrides --depth')
    gp.add_argument('--depths', type=Path, help='JSON depth distribution (see load_depths)')
    gp.add_argument('--shallow-root', type=Path, default=Path('data/tpcds_shallow'))
    gp.add_argument('--seeds', type=int, nargs='+', default=[0, 1, 2])
    gp.add_argument('--sf', type=float, default=1.0)
    gp.add_argument('--data-root', type=Path, default=Path('data/tpcds_dest'))
    gp.add_argument('--workers', type=int, default=16)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s')
    if args.cmd == 'generate':
        return generate(args)
    if any(s >= 100 for s in args.seeds):
        print('dev seeds only (0-99)', file=sys.stderr)
        return 1
    if args.output.exists():
        print(f'{args.output} exists; refusing to overwrite', file=sys.stderr)
        return 1
    dirs = {s: str(build(args.sf, s, PlantConfig.for_view('narrow'), args.data_root)) for s in args.seeds}
    jobs = [(dirs[s], s, f) for s in args.seeds for f in args.families]
    with ProcessPoolExecutor(args.workers) as ex:
        sessions = [r for block in ex.map(_baseline_block, jobs) for r in block]
    steps = annotate(sessions)
    args.output.mkdir(parents=True)
    steps.to_parquet(args.output / 'steps.parquet', index=False)
    print(pd.crosstab(steps.dataset, steps.action, normalize='index').round(3).to_string())
    return 0


if __name__ == '__main__':
    sys.exit(main())
