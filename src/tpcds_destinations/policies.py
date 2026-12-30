"""Analyst families whose behaviour does not follow the recogniser's likelihood.

G1 and G2 (in `trajectories.py`) choose moves by the change in distance to the
target, which is exactly the recogniser's model. These families do not:

**G3, insight-follower.** The analyst knows which segment to look at (the
plant's context atoms) and which attributes matter (the pattern's fields), but
not the pattern's values. Each step it either enters a missing context atom,
undoes a detour it has held for a while, pivots a pattern field to its most
salient value, or follows the data: a new filter drawn with probability
proportional to exp(lam * log-lift(atom | state) + kappa * [atom's field is a
pattern field]). Salience is lift (P(a | state) / P(a)), not the proposers'
deviation measure. Distance to the target never enters a choice. Without a
target (a null session) it is a pure insight-follower (kappa = 0, no context).

**G4, tuner/jumper (after SQLShare sessions).** Moves change several predicates
at once or sweep one attribute: a jump adds two or three predicates (each
missing target atom with probability 0.6, plus a salient decoy with probability
0.5); a sweep moves a filtered attribute to another value (to the target's value
with probability 0.4, otherwise a neighbouring value; numeric thresholds step
toward the target); a relax drops a decoy; an add enters one missing target
atom. Null sessions jump and sweep at random.

**GR, row-overlap analyst (a control for the recogniser's likelihood).** The
analyst pursues a whole destination, as G1 does, and has G1's moves (add or
change a filter, relax one, group; the snowflake atom only to complete the
target). It does not know which predicates are missing. It recognises how much
of what it wants is on screen: g(s) is the Jaccard overlap between the rows a
state s selects and the destination's rows, over the whole table (the quantity
the arrival test and `process_sim._gain` use). A move a from state s is drawn
with probability proportional to exp(row_beta * (g(s + a) - g(s))); with
row_gain = 'log' the gain is log(g(s + a) + ROW_EPS) - log(g(s) + ROW_EPS)
instead. A group move leaves the rows unchanged, so its gain is 0. The
predicate distance never enters a choice. Null sessions walk uniformly, as G1's do.

All keep the shared back and typo moves. A policy returns the new state and
grouping and the step's action type and field.
"""
from __future__ import annotations

import json
import math
import re

import numpy as np

from query_data_predictor.react_ida_gonogo import Atom
from .schema import BY_NAME


class Env:
    """Data access for analyst policies: lift of every atom within a state (cached per state)."""

    def __init__(self, backend, min_rows: int = 20, llm=None):
        self.backend = backend
        self.min_rows = min_rows
        self.llm = llm  # a cached caller (llm.Caller), for the GL family
        self.vocab = set(backend.atoms)
        self._cache: dict[frozenset, dict] = {}

    def log_lift(self, state: dict[str, Atom]) -> dict[Atom, float]:
        key = frozenset(state.values())
        if key in self._cache:
            return self._cache[key]
        b = self.backend
        n_ctx, counts = b.marginals(tuple(state.values()))
        out = {}
        for a, k in counts.items():
            if a.field in state or k < self.min_rows or k >= n_ctx:
                continue
            p0 = b.global_counts.get(a, 0) / b.n
            if p0 > 0:
                out[a] = math.log((k / n_ctx) / p0)
        if len(self._cache) > 4096:
            self._cache.clear()
        self._cache[key] = out
        return out


def _softmax_pick(items, scores, rng):
    s = np.asarray(scores, dtype=float)
    p = np.exp(s - s.max())
    return items[rng.choice(len(items), p=p / p.sum())]


def insight_follower(sim, state, grouping, target, plant, rng, t, config, memory):
    lam, kappa = config.lam, config.kappa
    context = {a.field: a for a in plant.context} if plant else {}
    pattern_fields = {a.field for a in plant.pattern} if plant else set()
    held = memory.setdefault('held', {})  # field -> steps held, for atoms that are detours
    for f in list(held):
        if f not in state:
            held.pop(f)
    for f, a in state.items():
        if context.get(f) != a and f not in pattern_fields:
            held[f] = held.get(f, 0) + 1
    s = dict(state)
    stale = [f for f, k in held.items() if k >= config.dwell]
    if stale and rng.random() < 0.6:
        f = min(stale, key=lambda x: (-held[x], x))
        s.pop(f)
        held.pop(f)
        return s, None, 'relax', f
    missing = [a for f, a in sorted(context.items()) if s.get(f) != a]
    if missing and rng.random() < 0.7:
        a = missing[rng.integers(len(missing))]
        s[a.field] = a
        return s, None, 'filter', a.field
    lift = sim.env.log_lift(s)
    present = [f for f in pattern_fields if f in s]
    if present and rng.random() < 0.3:  # reconsider a pattern attribute's value
        f = present[rng.integers(len(present))]
        rest = {g: a for g, a in s.items() if g != f}
        opts = [a for a, v in sim.env.log_lift(rest).items() if a.field == f]
        if opts:
            best = max(opts, key=lambda a: (sim.env.log_lift(rest)[a], str(a)))
            if best != s[f]:
                s[f] = best
                return s, None, 'filter', f
    cands = {a for f, atoms in sim.by_field.items() if f not in s for a in atoms}
    if all(s.get(f) == a for f, a in context.items()):  # snowflake attributes once the segment is in place
        cands |= {a for f in pattern_fields if f not in s for a in sim.deep.get(f, [])}
    cands = [a for a in cands if a in lift]
    if not cands:
        return s, None, 'filter', None
    cands.sort(key=str)
    scores = [lam * lift[a] + (kappa if a.field in pattern_fields else 0.0) for a in cands]
    a = _softmax_pick(cands, scores, rng)
    s[a.field] = a
    return s, None, 'filter', a.field


def tuner_jumper(sim, state, grouping, target, plant, rng, t, config, memory):
    s = dict(state)
    missing = [a for f, a in sorted(target.items()) if s.get(f) != a and BY_NAME[f].depth <= 1]
    decoys = sorted((f for f, a in s.items() if target.get(f) != a))
    u = rng.random()
    if u < config.p_jump or not s:  # several predicates at once
        added = [a for a in missing if rng.random() < 0.6] if target else []
        lift = sim.env.log_lift(s)
        free = sorted((a for a in lift if a.field not in s and a.field not in target and BY_NAME[a.field].depth <= 1),
                      key=lambda a: (-lift[a], str(a)))
        if (not added or rng.random() < 0.5) and free:
            added.append(free[rng.integers(min(len(free), 10))])
        if not target:
            fields = [f for f in sim.fields if f not in s]
            for f in rng.choice(fields, size=min(len(fields), int(rng.integers(2, 4))), replace=False):
                opts = sim.by_field[f]
                added.append(opts[rng.integers(len(opts))])
        for a in added[:3]:
            s[a.field] = a
        return s, None, 'filter', added[0].field if added else None
    if u < config.p_jump + 0.45 and s:  # sweep one filtered attribute
        f = sorted(s)[rng.integers(len(s))]
        opts = sim.by_field.get(f, [])
        if opts:
            if f in target and s[f] != target[f] and rng.random() < 0.4:
                s[f] = target[f]
            elif BY_NAME[f].numeric:
                same_op = sorted((a for a in opts if a.op == s[f].op), key=lambda a: float(a.term))
                i = same_op.index(s[f]) if s[f] in same_op else 0
                goal = same_op.index(target[f]) if f in target and target[f] in same_op else None
                step = (1 if goal > i else -1) if goal is not None and goal != i else int(rng.choice([-1, 1]))
                s[f] = same_op[min(max(i + step, 0), len(same_op) - 1)]
            else:
                s[f] = opts[rng.integers(len(opts))]
            return s, None, 'filter', f
    if decoys and rng.random() < 0.5:
        f = decoys[rng.integers(len(decoys))]
        s.pop(f)
        return s, None, 'relax', f
    if missing:
        a = missing[rng.integers(len(missing))]
        s[a.field] = a
        return s, None, 'filter', a.field
    for f, a in target.items():  # only the snowflake atom is left
        if f not in s and BY_NAME[f].depth >= 2 and all(s.get(g) == v for g, v in target.items() if g != f):
            s[f] = a
            return s, None, 'filter', f
    return s, None, 'filter', None


LLM_ANALYST = """You are a data analyst exploring a retail sales table (TPC-DS store_sales joined to its dimensions)
by adding and removing filters, one decision at a time.

Your task: {task}

Attributes (filters must use these names; categorical values must be listed values,
numeric filters use the listed thresholds):
{schema}

Your current filters: {state}
Rows matching them: {rows}

The values most over-represented in those rows, relative to the whole table (value: lift):
{salient}

Your recent steps (oldest first):
{recent}
{feedback}
Decide your next step. Reply with JSON only, one of:
{{"action": "filter", "field": ..., "op": "eq"|"ge"|"lt", "term": ...}}  (add or change a filter)
{{"action": "relax", "field": ...}}  (remove a filter)
"""


def _llm_task(plant) -> str:
    if plant is None:
        return 'Look around the data for anything interesting. There is no particular question.'
    seg = ' AND '.join(f'{a.field} = {a.term}' for a in plant.context)
    fields = ', '.join(sorted({a.field for a in plant.pattern}))
    return (f'Find what is unusual about the segment {seg}. Your manager suspects it shows up in '
            f'{fields}, but does not know which values. Work out the specific filters that describe it.')


def llm_analyst(sim, state, grouping, target, plant, rng, t, config, memory):
    """GL: an LLM (Haiku) chooses each move, told the segment and the attributes to look at, not the values.

    It sees the schema, its current filters and their size, the 15 most
    salient values under them, and its last five steps. Replies are validated
    against the vocabulary; an invalid reply is a wasted step, and the next
    prompt says why it was rejected (so a rejected reply is not simply repeated
    from the cache). Calls are cached by prompt, so sessions are reproducible. The random stream is not used, so the LLM's choices alone
    shape the session (back and typo moves still come from the simulator).
    """
    from .llm import schema_text
    env = sim.env
    lift = env.log_lift(state)
    top = sorted(lift.items(), key=lambda x: (-x[1], str(x[0])))[:15]
    rows = env.backend.count(tuple(state.values())) if state else env.backend.n
    recent = memory.setdefault('recent', [])
    feedback = memory.get('feedback')
    prompt = LLM_ANALYST.format(
        task=_llm_task(plant), schema=memory.setdefault('schema', schema_text(env.backend)),
        state=', '.join(f'{a.field} {a.op} {a.term}' for a in state.values()) or '(none)', rows=rows,
        salient='\n'.join(f'- {a.field} {a.op} {a.term}: {math.exp(v):.2f}' for a, v in top),
        recent='\n'.join(f'- {r}' for r in recent[-5:]) or '(none yet)',
        feedback=f'\nYour previous reply could not be applied: {feedback}\n' if feedback else '')
    reply = env.llm(prompt)
    s = dict(state)
    m = re.search(r'\{.*\}', reply or '', re.S)
    try:
        move = json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        move = {}
    if not isinstance(move, dict):
        move = {}
    f = move.get('field')
    memory['feedback'] = None
    if move.get('action') == 'relax' and f in s:
        s.pop(f)
        recent.append(f'removed the filter on {f}')
        return s, None, 'relax', f
    if move.get('action') == 'filter' and f in BY_NAME:
        term = str(move.get('term'))
        if BY_NAME[f].numeric:
            try:
                term = repr(float(term))
            except ValueError:
                term = None
        a = Atom(f, str(move.get('op')), term) if term is not None else None
        if a is not None and a in env.vocab:
            s[f] = a
            recent.append(f'filtered {f} {a.op} {a.term}')
            return s, None, 'filter', f
        valid = [x.term for x in env.backend.atoms if x.field == f and x.op == move.get('op')][:15]
        memory['feedback'] = (f'{f} {move.get("op")} {move.get("term")} is not an allowed filter. '
                              f'Allowed values for {f} include: {valid}.')
    else:
        memory['feedback'] = 'the reply was not one of the two JSON forms, or named a field that is not listed.'
    memory['invalid'] = memory.get('invalid', 0) + 1
    recent.append('(reply rejected)')
    return s, None, 'filter', None


ROW_EPS = 1e-6


def row_gains(sim, state, grouping, target, plant, config):
    """GR's moves from a state and each move's row-overlap gain (see the module docstring)."""
    acts = sim._actions(state, grouping, target)
    after = [tuple(sim._apply(state, grouping, a)[0].values()) for a in acts]
    j = np.asarray(sim.jaccard(after + [tuple(state.values())], tuple(plant.atoms)), dtype=float)
    if config.row_gain == 'log':
        j = np.log(j + ROW_EPS)
    elif config.row_gain != 'jaccard':
        raise ValueError(config.row_gain)
    return acts, j[:-1] - j[-1]


def row_overlap(sim, state, grouping, target, plant, rng, t, config, memory):
    if plant is None:  # no destination: a uniform walk over the same moves
        acts = sim._actions(state, grouping, target)
        act = acts[rng.integers(len(acts))]
    else:
        acts, gains = row_gains(sim, state, grouping, target, plant, config)
        logits = config.row_beta * gains
        p = np.exp(logits - logits.max())
        act = acts[rng.choice(len(acts), p=p / p.sum())]
    state, grouping = sim._apply(state, grouping, act)
    return state, grouping, act[0], act[1].field if act[0] == 'filter' else act[1]


POLICIES = {
    'G3': insight_follower,
    'G4': tuner_jumper,
    'GL': llm_analyst,
    'GR': row_overlap,
}
