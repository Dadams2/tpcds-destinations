"""Candidate destinations under a query budget: the proposal half of recognition.

A proposer reads the session prefix and the data and returns a pool of
candidate descriptions; the recogniser (`recognition.score`) then ranks the
pool by the likelihood of the analyst's moves. Separating the two lets us ask
how much of recognition's error is a destination never proposed (pool recall)
and how much is a proposed destination ranked too low.

**Budget unit: the scan.** One aggregate pass over a context: the counts of
every vocabulary atom within the rows a description selects (`Backend.marginals`,
one GROUP BY GROUPING SETS in SQL). A proposer is charged one scan for each
distinct context it asks about within a call, whether or not the backend has it
cached, so cached and uncached proposers are compared on the same footing.
Rows scanned (the context's size) is recorded alongside. History-free lists
computed once per database (`miners.generic_insights`) are free at query time,
for every proposer alike.

`budget=None` means unlimited.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
import heapq
import itertools
import math

from .methods import Context, Description, _clean, _norm
from .miners import generic_insights, generic_strength
from .schema import ATTRIBUTES, BY_NAME, FK_ATTRIBUTES, FK_ATTRIBUTES_A

MAX_GOALS = 500
QUALITY_FLOOR = 1e-4
SEARCH_CAP = MAX_GOALS - 120  # room for the free sources (crowd, generic insights)


class Ledger:
    """Charges scans for a proposer's data accesses and stops them when the budget is spent."""

    def __init__(self, backend, budget: int | None):
        self.backend = backend
        self.budget = budget
        self.scans = 0
        self.rows = 0
        self._done: dict[frozenset, dict] = {}

    @property
    def exhausted(self) -> bool:
        return self.budget is not None and self.scans >= self.budget

    def deviation(self, context: Description) -> dict | None:
        """In-context deviation of every atom (`Backend.deviation`), or None if the budget is spent."""
        key = frozenset(context)
        if key in self._done:
            return self._done[key]
        if self.exhausted:
            return None
        self.scans += 1
        n_ctx, _ = self.backend.marginals(tuple(context))
        self.rows += n_ctx
        out = self.backend.deviation(tuple(context))
        self._done[key] = out
        return out


@dataclass
class Pool:
    goals: list[Description] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)
    quality: list[float] = field(default_factory=list)  # data evidence (a deviation): a free prior for scoring
    scans: int = 0
    rows: int = 0

    def add(self, d, source: str, quality: float = 1.0) -> bool:
        d = _norm(_clean(d))
        if not d or len({a.field for a in d}) != len(d) or len(self.goals) >= MAX_GOALS:
            return False
        if d in self._index:
            return False
        self._index[d] = len(self.goals)
        self.goals.append(d)
        self.sources.append(source)
        self.quality.append(float(max(quality, QUALITY_FLOOR)))
        return True

    def __post_init__(self):
        self._index: dict[Description, int] = {}


def _rel(dev: dict, a, top: list) -> float:
    """Data evidence for a refinement: the added atom's deviation in its parent context,
    (P(a | C) - P(a)) * sqrt(P(a | C)). Absolute, so it is comparable across contexts."""
    return dev.get(a, QUALITY_FLOOR)


def _top(dev: dict, fixed: set[str], k: int) -> list:
    return [a for a, w in sorted(dev.items(), key=lambda x: (-x[1], str(x[0])))
            if w > 0 and a.field not in fixed][:k]


def recent_states(ctx: Context, budget: int | None = None) -> Pool:
    """P0: refinements of the last five distinct visited states, other sessions' endpoints, and
    the history-free generic insights (the pool `goal_recog` has always used).

    Each state: its eight most over-represented single additions; for one-atom
    states, also 5 x 5 two-atom additions. With an unlimited budget this is
    exactly `recognition._candidate_goals` as it was.
    """
    led = Ledger(ctx.backend, budget)
    pool = Pool()
    states = []
    for step in reversed(ctx.history):
        s = _norm(_clean(step.filters))
        if s and s not in states:
            states.append(s)
        if len(states) == 5:
            break
    for s in states:
        dev = led.deviation(s)
        if dev is None:
            break
        fixed = {a.field for a in s}
        top = _top(dev, fixed, 8)
        for a in top:
            pool.add(s + (a,), 'state', _rel(dev, a, top))
        if len(s) == 1:
            for a in top[:5]:
                dev2 = led.deviation(s + (a,))
                if dev2 is None:
                    break
                top2 = _top(dev2, fixed | {a.field}, 5)
                for c in top2:
                    pool.add(s + (a, c), 'state2', _rel(dev2, c, top2))
    _free(ctx, pool)
    pool.scans, pool.rows = led.scans, led.rows
    return pool


def _free(ctx: Context, pool: Pool):
    """What every proposer gets without scanning: other sessions' endpoints and the precomputed
    history-free insights."""
    first_crowd = len(pool.goals)
    for d in ctx.crowd:
        pool.add(d, 'crowd')
    n_crowd = len(pool.goals) - first_crowd
    strength = generic_strength(ctx.backend)
    for d, _ in generic_insights(ctx.backend)[:100]:
        pool.add(d, 'generic', strength.get(d, QUALITY_FLOOR))
    # Other sessions' endpoints carry no deviation of their own: give them the pool's
    # geometric-mean evidence, so the prior neither favours nor buries them.
    others = [q for i, q in enumerate(pool.quality) if not first_crowd <= i < first_crowd + n_crowd]
    neutral = math.exp(sum(math.log(q) for q in others) / len(others)) if others else 1.0
    for i in range(first_crowd, first_crowd + n_crowd):
        pool.quality[i] = neutral


def _visited(ctx: Context, n: int) -> list[Description]:
    """The last n distinct non-empty states, most recent first."""
    states = []
    for step in reversed(ctx.history):
        s = _norm(_clean(step.filters))
        if s and s not in states:
            states.append(s)
        if len(states) == n:
            break
    return states


def _done(pool: Pool, led: Ledger) -> Pool:
    pool.scans, pool.rows = led.scans, led.rows
    return pool


def history_free(ctx: Context, budget: int | None = None, per_node: int = 8) -> Pool:
    """PH, the equal-budget control: best-first refinement of the history-free insights'
    subspaces, by WRAcc order, ignoring the session entirely."""
    led = Ledger(ctx.backend, budget)
    pool = Pool()
    seen = set()
    for d, _ in generic_insights(ctx.backend):
        if led.exhausted:
            break
        for k in range(len(d) - 1, 0, -1):  # the insight's subspace, then smaller contexts
            base = d[:k]
            if base in seen:
                continue
            seen.add(base)
            dev = led.deviation(base)
            if dev is None:
                break
            top = _top(dev, {x.field for x in base}, per_node)
            for a in top:
                pool.add(base + (a,), 'search', _rel(dev, a, top))
    _free(ctx, pool)
    return _done(pool, led)


def frontier(ctx: Context, budget: int | None = None, per_node: int = 8, max_atoms: int = 5,
             n_seeds: int = 5) -> Pool:
    """P1: best-first search over the description lattice, ordered by the analyst's likelihood.

    The likelihood of the moves so far under a candidate goal reads no data, so
    ranking the frontier is free; each expansion spends one scan on the node's
    in-context deviation and adds its `per_node` best single refinements. Seeds
    are the recent visited states and each with one predicate dropped (an
    analyst's wrong turn undone). The node priority is its log-likelihood plus
    the log of its last refinement's relative deviation, so among refinements the
    trajectory cannot tell apart, the data decides.
    """
    from .recognition import BETA_HAT, loglik
    led = Ledger(ctx.backend, budget)
    pool = Pool()
    tag = 'hat@P1f'
    seeds: list[Description] = []
    for s in _visited(ctx, n_seeds):
        for d in [s] + [s[:i] + s[i + 1:] for i in range(len(s))] if len(s) > 1 else [s]:
            if d not in seeds:
                seeds.append(d)
    heap: list = []
    order = itertools.count()
    if seeds:
        for d, ll in zip(seeds, loglik(ctx, seeds, BETA_HAT, tag=tag)):
            heapq.heappush(heap, (-float(ll), next(order), d, QUALITY_FLOOR))
    expanded = set()
    while heap and not led.exhausted and len(pool.goals) < SEARCH_CAP:
        _, _, node, q_node = heapq.heappop(heap)
        if node in expanded:
            continue
        expanded.add(node)
        dev = led.deviation(node)
        if dev is None:
            break
        top = _top(dev, {a.field for a in node}, per_node)
        if not top:
            continue
        kids = []
        for a in top:
            c = _norm(node + (a,))
            q = _rel(dev, a, top)
            if pool.add(c, 'frontier', q) and len(c) < max_atoms:
                kids.append((c, q))
        if kids:
            lls = loglik(ctx, [c for c, _ in kids], BETA_HAT, tag=tag)
            for (c, q), ll in zip(kids, lls):
                heapq.heappush(heap, (-(float(ll) + math.log(q / dev[top[0]])), next(order), c, q))
    _free(ctx, pool)
    return _done(pool, led)


def core_sweep(ctx: Context, budget: int | None = None, window: int = 6, per_field: int = 5) -> Pool:
    """P2: the stable core of recent states, refined, plus the values of fields the analyst swept.

    Core: predicates of the current state that held in at least two of the last
    `window` states. Swept fields: fields that took two or more values, or were
    added and removed, in those states. Proposals: core plus its best
    refinements; core plus the best values of each swept field, and plus each
    value the analyst tried; then the same one level deeper from the core's best
    refinements.
    """
    led = Ledger(ctx.backend, budget)
    pool = Pool()
    states = list(reversed(_visited(ctx, window)))  # oldest first
    if states:
        cur = states[-1]
        held = Counter(a for s in states for a in s)
        core = tuple(a for a in cur if held[a] >= 2) or cur
        values: dict[str, set] = {}
        present: dict[str, int] = Counter()
        for s in states:
            for a in s:
                values.setdefault(a.field, set()).add(a)
                present[a.field] += 1
        swept = [f for f, v in values.items() if len(v) > 1 or (0 < present[f] < len(states))]
        cf = {a.field for a in core}
        dev = led.deviation(core)
        if dev is not None:
            top = _top(dev, cf, 8)
            for a in top:
                pool.add(core + (a,), 'core', _rel(dev, a, top))
            for f in swept:
                if f in cf:
                    continue
                for a in [x for x in _top(dev, cf, 10**6) if x.field == f][:per_field]:
                    pool.add(core + (a,), 'sweep', _rel(dev, a, top))
                for a in sorted(values[f], key=str):
                    pool.add(core + (a,), 'tried', _rel(dev, a, top))
            for a in _top(dev, cf, 8):
                if led.exhausted:
                    break
                d2 = led.deviation(core + (a,))
                if d2 is None:
                    break
                top2 = _top(d2, cf | {a.field}, 5)
                for c in top2:
                    pool.add(core + (a, c), 'core2', _rel(d2, c, top2))
    _free(ctx, pool)
    return _done(pool, led)


def _schema_neighbours(field: str) -> set[str]:
    """Attributes on the same join path: reached through the same first table from the fact
    table (customer, customer.household_demographics, ... share 'customer'), or carried by the
    same foreign key."""
    head = BY_NAME[field].table.split('.')[0]
    out = {a.name for a in ATTRIBUTES if a.table.split('.')[0] == head}
    for attrs in list(FK_ATTRIBUTES.values()) + list(FK_ATTRIBUTES_A.values()):
        if field in attrs:
            out |= set(attrs)
    return out - {field}


def schema_neighbour(ctx: Context, budget: int | None = None, n_states: int = 3, per_node: int = 8) -> Pool:
    """P3: refinements of recent states on attributes that share a table or a join path with
    attributes the analyst touched (where join-only and compositional patterns sit), then
    ordinary refinements with what budget remains."""
    led = Ledger(ctx.backend, budget)
    pool = Pool()
    touched = {a.field for s in _visited(ctx, 10) for a in s} | {st.field for st in ctx.history if st.field}
    near = set().union(*(_schema_neighbours(f) for f in touched)) if touched else set()
    states = _visited(ctx, n_states)
    devs = []
    for s in states:
        dev = led.deviation(s)
        if dev is None:
            break
        devs.append((s, dev))
        fixed = {a.field for a in s}
        top = _top(dev, fixed, 10**6)
        for a in [x for x in top if x.field in near][:per_node]:
            pool.add(s + (a,), 'neighbour', _rel(dev, a, top))
    for s, dev in devs:  # two-step on neighbours of the most recent state
        fixed = {a.field for a in s}
        for a in [x for x in _top(dev, fixed, 10**6) if x.field in near][:4]:
            d2 = led.deviation(s + (a,))
            if d2 is None:
                break
            top2 = _top(d2, fixed | {a.field}, 10**6)
            for c in [x for x in top2 if x.field in near][:4]:
                pool.add(s + (a, c), 'neighbour2', _rel(d2, c, top2))
        top = _top(dev, fixed, per_node)
        for a in top:
            pool.add(s + (a,), 'state', _rel(dev, a, top))
        break
    _free(ctx, pool)
    return _done(pool, led)


def portfolio(ctx: Context, budget: int | None = None, split=(0.5, 0.25, 0.25)) -> Pool:
    """Pportfolio: the budget split across P1, P2 and P3, pools merged in that order."""
    parts = [frontier, core_sweep, schema_neighbour]
    pool = Pool()
    scans = rows = 0
    for fn, share in zip(parts, split):
        b = None if budget is None else max(1, int(round(budget * share)))
        p = fn(ctx, b)
        for d, src, q in zip(p.goals, p.sources, p.quality):
            pool.add(d, src, q)
        scans += p.scans
        rows += p.rows
    pool.scans, pool.rows = scans, rows
    return pool


def duo(ctx: Context, budget: int | None = None, parts=None, split=(0.5, 0.5)) -> Pool:
    """Pduo: half the budget on the trajectory frontier (P1), half on history-free search (PH);
    pools merged. Scored with the data-evidence prior, the trajectory's likelihood and the
    data's own interestingness compete for the top of the list."""
    parts = parts or (frontier, history_free)
    pool = Pool()
    scans = rows = 0
    for fn, share in zip(parts, split):
        b = None if budget is None else max(1, int(round(budget * share)))
        p = fn(ctx, b)
        for d, src, q in zip(p.goals, p.sources, p.quality):
            pool.add(d, src, q)
        scans += p.scans
        rows += p.rows
    pool.scans, pool.rows = scans, rows
    return pool


def duo0(ctx: Context, budget: int | None = None) -> Pool:
    """Pduo0: as Pduo, with the existing pool (P0) as the trajectory half."""
    return duo(ctx, budget, parts=(recent_states, history_free))


PROPOSERS = {
    'P0': recent_states,
    'PH': history_free,
    'P1': frontier,
    'P2': core_sweep,
    'P3': schema_neighbour,
    'Pmix': portfolio,
    'Pduo': duo,
    'Pduo0': duo0,
}
