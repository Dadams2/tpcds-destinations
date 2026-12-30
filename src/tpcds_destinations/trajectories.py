"""Simulated analyst sessions over the planted database.

A state is a description (one atom per attribute at most). Actions: filter on a
new attribute, pivot an existing filter to another value, relax a filter, group
by an attribute, go back to an earlier state, or a mistyped filter that returns
nothing. The distance to the target description counts missing target atoms
(half a step if the analyst is grouping by that attribute) plus extra atoms.

G1 (Boltzmann): P(action) is proportional to exp(-beta * change in distance).
beta = 0 is a random walk; beta = inf always takes a distance-reducing action.
G2 (Markov -> oracle): each step is greedy with probability 1 - exp(-t / tau),
otherwise uniform, so sessions drift early and converge late.

Back and typo moves happen with fixed probabilities in both families. A session
ends when its display reaches the target (Jaccard >= ARRIVAL) or after
max_steps. Null sessions have no target and walk at random.

The target's snowflake-hop atom (income band) is only ever added as the last
step, so earlier steps never filter on that table.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import math

import numpy as np

from query_data_predictor.react_ida_gonogo import Atom
from .plant import Plant
from .policies import POLICIES
from .schema import BY_NAME

ARRIVAL = 0.9


@dataclass(frozen=True)
class GenConfig:
    family: str = 'G1'  # 'G1' Boltzmann, 'G2' Markov -> oracle; 'G3', 'G4', 'GR' in policies.py
    beta: float = 1.0
    tau: float = 10.0
    p_back: float = 0.1
    p_typo: float = 0.05
    max_steps: int = 40
    lam: float = 1.5  # G3: weight on log-lift
    kappa: float = 2.0  # G3: preference for the pattern's attributes
    dwell: int = 2  # G3: steps a detour is held before it may be undone
    p_jump: float = 0.3  # G4: share of multi-predicate steps
    row_beta: float = 0.0  # GR: inverse temperature of the softmax over the row-overlap gain
    row_gain: str = 'jaccard'  # GR: 'jaccard' (change in row Jaccard) or 'log' (change in its log)


@dataclass
class Step:
    action_type: str  # filter | relax | group | back | start
    field: str | None
    filters: tuple[Atom, ...]
    grouping: tuple[str, ...]
    typo: bool = False
    kind: str = ''  # process-model analysts: the step in the real-log vocabulary (process_sim.py)
    goal: str | None = None  # dials (dials.py): the plant id pursued when the step was taken
    events: tuple = ()  # dials: what happened at this step ('noticed:P', 'adopted:P', 'switch:P', ...)
    scale: float | None = None  # dials: the step's scale level (GreenBudget with scale)


@dataclass
class SimSession:
    session_id: str
    plant: Plant | None
    steps: list[Step]
    arrival: int | None  # index into steps of the arriving step, if any
    endpoint: tuple[Atom, ...]  # the last non-typo state
    stopped: int | None = None  # step after which the analyst accepted a suggestion (elicitation)
    goals: list = field(default_factory=list)  # dials: (step, plant) each time the active goal changed
    satisfied_at: int | None = None  # dials: the step whose state a stop rule accepted
    events: list = field(default_factory=list)  # dials: (step, event, detail)
    end: str = ''  # dials: why the session ended (arrival, satisfied, budget, stop, length, cap, infeasible)

    @property
    def target(self) -> tuple[Atom, ...]:
        return tuple(self.plant.atoms) if self.plant else ()


class Simulator:
    def __init__(self, atoms: list[Atom], jaccard, rng_seed, env=None):
        """atoms: the vocabulary; jaccard(candidates, target) -> list of floats (scoring access);
        env: data access for the policies in `policies.py` (G3, G4)."""
        self.jaccard = jaccard
        self.env = env
        self.by_field: dict[str, list[Atom]] = {}
        self.deep: dict[str, list[Atom]] = {}
        for a in atoms:
            if BY_NAME[a.field].depth <= 1:
                self.by_field.setdefault(a.field, []).append(a)
            else:
                self.deep.setdefault(a.field, []).append(a)
        self.fields = sorted(self.by_field)
        self.seed = rng_seed

    def _distance(self, state: dict[str, Atom], grouping: str | None, target: dict[str, Atom]) -> float:
        d = 0.0
        for f, t in target.items():
            if state.get(f) != t:
                d += 0.5 if grouping == f and f not in state else 1.0
        d += sum(1 for f, a in state.items() if target.get(f) != a)
        return d

    def _actions(self, state: dict[str, Atom], grouping: str | None, target: dict[str, Atom]) -> list[tuple]:
        acts = []
        for f in self.fields:
            if f in state:
                acts += [('filter', a) for a in self.by_field[f] if a != state[f]]
                acts.append(('relax', f))
            else:
                acts += [('filter', a) for a in self.by_field[f]]
                if grouping != f:
                    acts.append(('group', f))
        # The snowflake atom may only complete an otherwise reached target.
        for f, t in target.items():
            if BY_NAME[f].depth >= 2 and f not in state and all(state.get(g) == u for g, u in target.items() if g != f):
                acts.append(('filter', t))
        return acts

    @staticmethod
    def _apply(state, grouping, act):
        kind, x = act
        s = dict(state)
        if kind == 'filter':
            s[x.field] = x
            return s, None
        if kind == 'relax':
            s.pop(x)
            return s, None
        return s, x  # group

    def run(self, session_id: str, plant: Plant | None, config: GenConfig, seed_parts, on_step=None) -> SimSession:
        """Simulate one session.

        on_step(steps, plant), if given, is called after every step that does not
        arrive, before the analyst's next step (when a system could show
        suggestions). It may return 'stop' (the analyst accepted a suggestion and
        the session ends) or ('retarget', obj) where obj.atoms is a new target (the
        analyst was steered). It must not use this simulator's random state, so a
        hook that never intervenes leaves the session unchanged.
        """
        rng = np.random.default_rng(list(seed_parts))
        target = {a.field: a for a in plant.atoms} if plant else {}
        state: dict[str, Atom] = {}
        grouping = None
        history = [dict(state)]
        steps = [Step('start', None, (), ())]
        arrival = None
        stopped = None
        memory: dict = {}  # per-session state of a policy
        for t in range(1, config.max_steps + 1):
            u = rng.random()
            typo_step = False
            if u < config.p_back and len(history) > 1:
                history.pop()
                state, grouping = dict(history[-1]), None
                steps.append(Step('back', None, tuple(state.values()), ()))
            elif u < config.p_back + config.p_typo:
                f = self.fields[rng.integers(len(self.fields))]
                typo = Atom(f, 'eq', '~typo~') if not BY_NAME[f].numeric else Atom(f, 'ge', '1e18')
                steps.append(Step('filter', f, tuple({**state, f: typo}.values()), (), typo=True))
                typo_step = True
            elif config.family in POLICIES:
                state, grouping, kind, field_ = POLICIES[config.family](
                    self, state, grouping, target, plant, rng, t, config, memory)
                if kind != 'group':
                    history.append(dict(state))
                steps.append(Step(kind, field_, tuple(state.values()), (grouping,) if grouping else ()))
            else:
                acts = self._actions(state, grouping, target)
                if plant is None:
                    greedy = False
                    beta = 0.0
                elif config.family == 'G2':
                    greedy = rng.random() < 1 - math.exp(-t / config.tau)
                    beta = math.inf if greedy else 0.0
                else:
                    beta = config.beta
                d0 = self._distance(state, grouping, target)
                deltas = np.array([self._distance(*self._apply(state, grouping, a), target) - d0 for a in acts])
                if math.isinf(beta):
                    best = np.flatnonzero(deltas == deltas.min())
                    choice = best[rng.integers(len(best))]
                else:
                    logits = -beta * deltas
                    p = np.exp(logits - logits.max())
                    choice = rng.choice(len(acts), p=p / p.sum())
                act = acts[choice]
                state, grouping = self._apply(state, grouping, act)
                if act[0] != 'group':
                    history.append(dict(state))
                field_ = act[1].field if act[0] == 'filter' else act[1]
                steps.append(Step(act[0], field_, tuple(state.values()), (grouping,) if grouping else ()))
            if not typo_step and plant is not None and self._distance(state, None, target) <= 1:
                if self.jaccard([tuple(state.values())], tuple(plant.atoms))[0] >= ARRIVAL:
                    arrival = len(steps) - 1
                    break
            if on_step is not None:
                res = on_step(steps, plant)
                if res == 'stop':
                    stopped = len(steps) - 1
                    break
                if isinstance(res, tuple) and res[0] == 'retarget':
                    plant = res[1]
                    target = {a.field: a for a in plant.atoms}
        endpoint = next(s.filters for s in reversed(steps) if not s.typo)
        return SimSession(session_id, plant, steps, arrival, endpoint, stopped)


def block_targets(plants: list[Plant], sharing: str, n_null: int, seed_parts) -> list[Plant | None]:
    """Which plant each session in a block pursues."""
    rng = np.random.default_rng(list(seed_parts))
    if sharing == 'unique':
        targets = list(plants)
    elif sharing == 'shared':
        order = rng.permutation(len(plants))
        w = 1.0 / np.arange(1, len(plants) + 1) ** 1.1
        picks = rng.choice(len(plants), size=len(plants), p=w / w.sum())
        targets = [plants[order[i]] for i in picks]
    else:
        raise ValueError(sharing)
    return targets + [None] * n_null
