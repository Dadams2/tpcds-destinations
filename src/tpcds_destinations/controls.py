"""Controls for goal recognition (search-paper tpcds-controls-prereg.md).

**pool_overlap: goal_recog's candidate pool, ranked without a model of the analyst.** At every
prefix it takes exactly the candidates `recognition._candidate_goals` builds for `goal_recog`
(refinements of the last five visited states, other sessions' endpoints, the history-free miner's
top 100; at most 500) and ranks them by how much they share with the states the analyst has
visited:

    score(g) = sum over visited states s_j of DECAY^age_j * sim(g, s_j)

The visited states are the filter sets after each observed step, mistyped steps skipped, repeats
kept (a state the analyst stays in or returns to counts again); age 0 is the latest. sim is a
predicate-set similarity, an atom matching only itself (same attribute, operator and value):
'count' |g & s|, 'jaccard' |g & s| / |g | s|, 'precision' |g & s| / |g|. Ties keep the pool's order,
as they do in `goal_recog`. No likelihood, no beta, no action model, no data access beyond what
building the pool costs.

`pool_overlap` is the primary variant: sim 'count', DECAY 1. Its score is the number of (observed
step, predicate) pairs in which a predicate of the candidate was in the analyst's filters, so each
predicate counts once for every step the analyst kept it. It was chosen on dev seeds 0-9 as the
strongest of the twelve variants below (tpcds-destinations artifacts/controls-dev1/summary.md);
the variant written down before that comparison was 'jaccard' with DECAY 0.8.
`pool_overlap@<sim>:<decay>` names any variant; `pool_overlap@count:0` reads the current filters
only (no history).
"""
from __future__ import annotations

import math

import numpy as np

from .methods import Context, Scored, _clean, _norm
from .policies import ROW_EPS
from .recognition import _candidate_goals
from .schema import BY_NAME

SIM = 'count'
DECAY = 1.0
SIMS = ('count', 'jaccard', 'precision')
DECAYS = (0.0, 0.5, 0.8, 1.0)


def visited_states(history) -> list[frozenset]:
    """Filter sets after each observed step, latest first; mistyped steps and the start are skipped."""
    return [frozenset(_norm(_clean(step.filters))) for step in reversed(history[1:]) if not step.typo]


def overlap_scores(goals, states, sim: str = SIM, decay: float = DECAY) -> list[float]:
    if sim not in SIMS:
        raise ValueError(sim)
    out = []
    for g in goals:
        gs = frozenset(g)
        total = 0.0
        for age, s in enumerate(states):
            w = decay ** age  # 0.0 ** 0 == 1.0: decay 0 reads the latest state only
            if w == 0.0:
                break
            inter = len(gs & s)
            if not inter:
                continue
            total += w * (inter if sim == 'count' else inter / len(gs | s) if sim == 'jaccard' else inter / len(gs))
        out.append(total)
    return out


def pool_overlap_method(sim: str = SIM, decay: float = DECAY):
    def m(ctx: Context, k: int) -> list[Scored]:
        goals = _candidate_goals(ctx)
        if not goals:
            ctx.resources['_pool'] = dict(goals=[], scans=None, rows=None)
            return []
        scores = overlap_scores(goals, visited_states(ctx.history), sim, decay)
        order = sorted(range(len(goals)), key=lambda i: -scores[i])  # stable: ties keep pool order
        ranked = [(goals[i], float(scores[i])) for i in order]
        ctx.resources['_pool'] = dict(goals=[g for g, _ in ranked], scans=None, rows=None)
        return ranked[:k]
    return m


m_pool_overlap = pool_overlap_method()
VARIANTS = {f'pool_overlap@{sim}:{decay:g}': pool_overlap_method(sim, decay) for sim in SIMS for decay in DECAYS}


# ---------------------------------------------------------------- the GR analyst's matched oracle
#
# `goal_recog_matched` under the GR family (policies.row_overlap): the same candidate pool, ranked by
# the likelihood of the observed moves under GR's own rule, with its temperature and gain told. For a
# candidate goal g, a move a from state s has probability proportional to
# exp(row_beta * (gain(s + a, g) - gain(s, g))) over the simulator's moves, where gain is the row
# Jaccard with g's rows (or its log). It is an oracle (a ceiling), not a baseline: it shows what the
# pool allows when the recogniser's model is the analyst's.

_ROW_INDEX: dict[str, dict] = {}
ROWS_CACHED = 40_000_000  # row ids kept per session (int32), before the cache is emptied


def _row_index(backend) -> dict:
    """Per database: every depth <= 1 attribute as one small code per row (0 is null; a measure's
    code is its interval between thresholds), and each atom as a 0/1 vector over the codes, so the
    number of rows of a set that satisfy every atom comes from one histogram of the set's codes."""
    key = str(backend.db_dir)
    v = _ROW_INDEX.get(key)
    if v is not None and v['backend'] is backend:
        return v
    by_field: dict[str, list] = {}
    for a in backend.atoms:
        if BY_NAME[a.field].depth <= 1:
            by_field.setdefault(a.field, []).append(a)
    fields = sorted(by_field)
    atoms = [a for f in fields for a in by_field[f]]
    index = {a: i for i, a in enumerate(atoms)}
    codes, offsets, vectors, total = [], {}, {}, 0
    for f in fields:
        if BY_NAME[f].numeric:
            ts = sorted({float(a.term) for a in by_field[f]})
            x = backend._nums[f]
            c = np.searchsorted(ts, x, side='right') + 1  # 1 + the number of thresholds at or below x
            c[np.isnan(x)] = 0
            width = len(ts) + 2
            for a in by_field[f]:
                k = ts.index(float(a.term))
                vec = np.zeros(width, dtype=bool)
                if a.op == 'ge':
                    vec[k + 2:] = True
                elif a.op == 'lt':
                    vec[1:k + 2] = True
                else:
                    raise ValueError(a)
                vectors[a] = vec
        else:
            cats = backend._cats[f]
            c = backend._codes[f] + 1
            width = len(cats) + 1
            for a in by_field[f]:
                if a.op != 'eq':
                    raise ValueError(a)
                vec = np.zeros(width, dtype=bool)
                if a.term in cats:
                    vec[cats.index(a.term) + 1] = True
                vectors[a] = vec
        if width > 255:
            raise ValueError(f'{f}: too many values for the row index')
        codes.append(c.astype(np.uint8))
        offsets[f] = total
        total += width
    member = np.zeros((len(atoms), total), dtype=bool)  # atom x global code
    for a, i in index.items():
        member[i, offsets[a.field]:offsets[a.field] + len(vectors[a])] = vectors[a]
    _ROW_INDEX.clear()
    v = _ROW_INDEX[key] = dict(
        backend=backend, by_field=by_field, fields=fields, index=index, col={f: j for j, f in enumerate(fields)},
        codes=np.ascontiguousarray(np.stack(codes, axis=1)), offsets=np.array([offsets[f] for f in fields], dtype=np.int32),
        member=member, weights=member.astype(np.float64), total=total)
    return v


def _step_moves(backend, ix, state: dict, grouping) -> dict:
    """The simulator's moves from a state (Simulator._actions, without the snowflake atom), the
    number of rows each one's result selects, and where each move's overlap with a goal comes
    from. None of it depends on the goal."""
    n_s, in_s = backend.marginals(tuple(state.values()))
    acts, sizes = [], []
    add_pos, add_atom, group_pos, pivots = [], [], [], {}
    for f in ix['fields']:
        if f in state:
            n_rest, in_rest = backend.marginals(tuple(a for g, a in state.items() if g != f))
            pos, which = [], []
            for a in ix['by_field'][f]:
                if a != state[f]:
                    pos.append(len(acts))
                    which.append(ix['index'][a])
                    acts.append(('filter', a))
                    sizes.append(in_rest.get(a, 0))
            pivots[f] = (np.array(pos, dtype=int), np.array(which, dtype=int), len(acts))
            acts.append(('relax', f))
            sizes.append(n_rest)
        else:
            for a in ix['by_field'][f]:
                add_pos.append(len(acts))
                add_atom.append(ix['index'][a])
                acts.append(('filter', a))
                sizes.append(in_s.get(a, 0))
            if grouping != f:
                group_pos.append(len(acts))
                acts.append(('group', f))
                sizes.append(n_s)
    return dict(acts=acts, where={a: i for i, a in enumerate(acts)}, sizes=np.asarray(sizes, dtype=float), n_s=float(n_s),
                in_s=in_s, add_pos=np.array(add_pos, dtype=int), add_atom=np.array(add_atom, dtype=int),
                group_pos=np.array(group_pos, dtype=int), pivots=pivots)


def _jaccard(inter, size, n_g):
    union = size + n_g - inter
    return np.divide(inter, union, out=np.zeros_like(union, dtype=float), where=union > 0)


def _row_log_likelihood(ctx: Context, goal_d, row_beta: float, row_gain: str, steps: dict, resume=None,
                        rows_cache: dict | None = None):
    """Log-likelihood of the history under the goal for the GR analyst; `resume` as in
    recognition._log_likelihood. `steps` caches what does not depend on the goal."""
    b = ctx.backend
    ix = _row_index(b)
    history = ctx.history
    goal = {a.field: a for a in goal_d}
    start, total, state, grouping = resume if resume is not None else (1, 0.0, {}, None)
    state = dict(state)
    rows = None
    codes, offsets, total_codes = ix['codes'], ix['offsets'], ix['total']
    for t in range(start, len(history)):
        step = history[t]
        if step.typo:
            continue
        if step.action_type == 'back':
            state, grouping = {a.field: a for a in _clean(step.filters)}, None
            continue
        after = {a.field: a for a in _clean(step.filters)}
        if step.action_type == 'group':
            g_new = step.grouping[0] if step.grouping else step.field
            taken = ('group', g_new)
        elif step.action_type == 'relax':
            g_new, taken = None, ('relax', step.field)
        else:
            g_new, taken = None, ('filter', after.get(step.field))
        if rows is None:  # the goal's rows and the histogram of their codes, read once per session
            got = rows_cache.get(goal_d) if rows_cache is not None else None
            if got is None:
                rows = np.flatnonzero(b.mask(goal_d)).astype(np.int32)
                got = (rows, np.bincount((codes[rows].astype(np.int32) + offsets).ravel(), minlength=total_codes))
                if rows_cache is not None:
                    if sum(len(r) for r, _ in rows_cache.values()) + len(rows) > ROWS_CACHED:
                        rows_cache.clear()
                    rows_cache[goal_d] = got
            rows, hist_all = got
            n_g = len(rows)

        def holds(a):  # which of the goal's rows satisfy an atom
            if a in ix['index']:
                j = ix['col'][a.field]
                return ix['member'][ix['index'][a]][codes[rows, j].astype(np.intp) + offsets[j]]
            return b.mask((a,))[rows]

        key = ('_rowstep', t, id(step))
        mv = steps.get(key)
        if mv is None:
            mv = steps[key] = _step_moves(b, ix, state, grouping)
        each = {f: holds(a) for f, a in state.items()}
        m = np.ones(n_g, dtype=bool)
        for x in each.values():
            m &= x
        n_now = float(m.sum())
        inter = np.empty(len(mv['acts']))
        hist = hist_all if not state else np.bincount(
            (codes[rows[m]].astype(np.int32) + offsets).ravel(), minlength=total_codes)
        inter[mv['add_pos']] = (ix['weights'] @ hist)[mv['add_atom']]
        inter[mv['group_pos']] = n_now
        for f, (pos, which, relax_pos) in mv['pivots'].items():
            if len(state) == 1:  # dropping the only filter leaves every row of the goal
                hist_f, n_rest = hist_all, float(n_g)
            else:
                m_rest = np.ones(n_g, dtype=bool)
                for g, x in each.items():
                    if g != f:
                        m_rest &= x
                j = ix['col'][f]
                hist_f = np.bincount(codes[rows[m_rest], j].astype(np.intp) + offsets[j], minlength=total_codes)
                n_rest = float(m_rest.sum())
            inter[pos] = (ix['weights'][which] @ hist_f) if len(which) else 0.0
            inter[relax_pos] = n_rest
        sizes, where = mv['sizes'], mv['where']
        # The snowflake atom may only complete an otherwise reached goal (Simulator._actions).
        extra = [a for f, a in goal.items() if BY_NAME[f].depth >= 2 and f not in state
                 and all(state.get(g) == u for g, u in goal.items() if g != f)]
        if extra:
            where = dict(where)
            for a in extra:
                where[('filter', a)] = len(sizes)
                sizes = np.append(sizes, mv['in_s'].get(a, 0))
                inter = np.append(inter, n_now)  # every row of the goal satisfies its own atom
        j_after = _jaccard(inter, sizes, n_g)
        j_now = float(_jaccard(np.array([n_now]), np.array([mv['n_s']]), n_g)[0])
        if row_gain == 'log':
            j_after, j_now = np.log(j_after + ROW_EPS), math.log(j_now + ROW_EPS)
        elif row_gain != 'jaccard':
            raise ValueError(row_gain)
        logits = row_beta * (j_after - j_now)
        top = logits.max()
        log_z = top + math.log(float(np.exp(logits - top).sum()))
        i = where.get(taken)
        # a move the analyst cannot make under this goal has probability 0
        total += float(logits[i] - log_z) if i is not None else math.log(1e-300)
        state, grouping = after, g_new
    return total, (len(history), total, state, grouping)


def recognise_rows(ctx: Context, k: int, row_beta: float, row_gain: str = 'jaccard') -> list[Scored]:
    """`goal_recog`'s pool ranked by the GR analyst's own likelihood (uniform prior)."""
    goals = _candidate_goals(ctx)
    if not goals:
        ctx.resources['_pool'] = dict(goals=[], scans=None, rows=None)
        return []
    session = len(ctx.history) > 1 and id(ctx.history[1])
    cache = ctx.resources.setdefault(('_llrow', session), {})
    steps = ctx.resources.setdefault(('_rowsteps', session), {})
    rows_cache = ctx.resources.setdefault(('_rowsof', session), {})
    ll = []
    for g in goals:
        resume = cache.get(g)
        if resume is not None and resume[0] > len(ctx.history):
            resume = None
        total, cache[g] = _row_log_likelihood(ctx, g, row_beta, row_gain, steps, resume, rows_cache)
        ll.append(total)
    ll = np.asarray(ll)
    post = np.exp(ll - ll.max())
    post /= post.sum()
    order = np.argsort(-post, kind='stable')
    ranked = [(goals[i], float(post[i])) for i in order]
    ctx.resources['_pool'] = dict(goals=[g for g, _ in ranked], scans=None, rows=None)
    return ranked[:k]
