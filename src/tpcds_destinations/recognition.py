"""Goal recognition over candidate destinations (after Ramirez & Geffner 2010; Baker et al. 2009).

P(G | O) is proportional to P(G) * prod_t P(a_t | s_t, G), where each observed
filter, relax or group action is scored under a Boltzmann model of the analyst:
P(a | s, G) = exp(-beta * delta_d(a)) / Z. Here delta_d is the change in distance
to G (missing goal predicates, half if the analyst is grouping by that
attribute, plus extra predicates), and Z sums over the same action space the
simulator uses (add, change or drop a filter on a depth <= 1 attribute, or group
by one). Back moves and mistyped filters do not depend on the goal and are
skipped. Z has a closed form per attribute, so hundreds of goals are cheap.

Candidate goals (prior uniform, at most 500):
- the history-free generic insights (`miners.generic_insights`, top 100);
- refinements of the last five distinct states the analyst visited: one or
  two predicates added by in-context deviation;
- other sessions' endpoints.

Variants:
- `goal_recog`: beta = 3.87, the value fitted on REACT-IDA, used for every
  generator (a mis-specified model, as a real system would have);
- `goal_recog_matched` (an oracle, not a baseline): told the simulator's
  family and beta (and, for G2, its greedy-or-uniform mixture schedule);
- `goal_recog_nopeers` (an ablation): `goal_recog` without other sessions'
  endpoints among its candidates; nothing else changes.
"""
from __future__ import annotations

import math

import numpy as np

from query_data_predictor.react_ida_gonogo import Atom
from .methods import Context, Description, Scored, _clean, _norm
from .miners import generic_insights
from .schema import BY_NAME

BETA_HAT = 3.87
MAX_GOALS = 500
# Likelihood step evaluations (one goal, one observed action), for comparing recognisers' cost.
EVALS = [0]


def _fields(backend) -> dict[str, int]:
    """Atoms per depth <= 1 attribute: the simulator's filter alternatives."""
    counts: dict[str, int] = {}
    for a in backend.atoms:
        if BY_NAME[a.field].depth <= 1:
            counts[a.field] = counts.get(a.field, 0) + 1
    return counts


def _goal_atoms_in_vocab(backend) -> set[Atom]:
    return set(backend.atoms)


def _candidate_goals(ctx: Context, peers: bool = True) -> list[Description]:
    b = ctx.backend
    goals: dict[Description, None] = {}

    def add(d):
        d = _norm(_clean(d))
        if d and len({a.field for a in d}) == len(d):
            goals.setdefault(d, None)

    states = []
    for step in reversed(ctx.history):
        s = _norm(_clean(step.filters))
        if s and s not in states:
            states.append(s)
        if len(states) == 5:
            break
    for s in states:
        dev = b.deviation(s)
        fixed = {a.field for a in s}
        top = [a for a, w in sorted(dev.items(), key=lambda x: (-x[1], str(x[0]))) if w > 0 and a.field not in fixed]
        for a in top[:8]:
            add(s + (a,))
        if len(s) == 1:
            for a in top[:5]:
                dev2 = b.deviation(s + (a,))
                fixed2 = fixed | {a.field}
                top2 = [x for x, w in sorted(dev2.items(), key=lambda y: (-y[1], str(y[0])))
                        if w > 0 and x.field not in fixed2]
                for c in top2[:5]:
                    add(s + (a, c))
    for d in (ctx.crowd if peers else ()):
        add(d)
    for d, _ in generic_insights(b)[:100]:
        add(d)
    return list(goals)[:MAX_GOALS]


def _delta_table(state: dict, grouping, goal: dict, nf: dict[str, int], vocab: set[Atom]):
    """(delta, count) pairs over the action space, and a function giving one action's delta."""
    def in_goal(f):
        return f in goal

    H = 0.5 if (grouping is not None and grouping in goal and grouping not in state) else 0.0
    out = []
    for f, n in nf.items():
        if f in state:
            x = state[f]
            if in_goal(f):
                if x == goal[f]:
                    out.append((2.0 + H, n - 1))   # pivot away from the goal value
                    out.append((1.0 + H, 1))       # relax a correct predicate
                else:
                    reachable = goal[f] in vocab
                    out.append((-2.0 + H, 1 if reachable else 0))
                    out.append((0.0 + H, n - 1 - (1 if reachable else 0)))
                    out.append((-1.0 + H, 1))
            else:
                out.append((0.0 + H, n - 1))
                out.append((-1.0 + H, 1))
        else:
            if in_goal(f) and goal[f] in vocab:
                out.append((-1.0 + H, 1))
                out.append((1.0 + H, n - 1))
            else:
                out.append((1.0 + H, n))
            if grouping != f:
                out.append((H - (0.5 if in_goal(f) else 0.0), 1))
    return out, H


def _action_delta(state: dict, grouping, goal: dict, kind: str, after: dict, group_field) -> float:
    def dist(s, g):
        d = 0.0
        for f, t in goal.items():
            if s.get(f) != t:
                d += 0.5 if g == f and f not in s else 1.0
        return d + sum(1 for f, a in s.items() if goal.get(f) != a)

    d0 = dist(state, grouping)
    if kind == 'group':
        return dist(state, group_field) - d0
    return dist(after, None) - d0


def log_likelihood(history, goal_d: Description, nf, vocab, beta: float, mixture=None, resume=None):
    """Log-likelihood of the history under the goal.

    resume = (t, total, state, grouping), as returned by _log_likelihood, continues
    from an earlier call on a prefix of the same history.
    """
    total, _ = _log_likelihood(history, goal_d, nf, vocab, beta, mixture, resume)
    return total


def _log_likelihood(history, goal_d: Description, nf, vocab, beta: float, mixture=None, resume=None):
    goal = {a.field: a for a in goal_d}
    start, total, state, grouping = resume if resume is not None else (1, 0.0, {}, None)
    state = dict(state)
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
            delta = _action_delta(state, grouping, goal, 'group', after, g_new)
        else:
            g_new = None
            delta = _action_delta(state, grouping, goal, step.action_type, after, None)
        EVALS[0] += 1
        table, _ = _delta_table(state, grouping, goal, nf, vocab)
        deltas = np.array([d for d, c in table if c > 0])
        counts = np.array([c for d, c in table if c > 0], dtype=float)
        n_act = counts.sum()
        if math.isinf(beta):
            dmin = deltas.min()
            p_model = (1.0 / counts[deltas == dmin].sum()) if delta <= dmin + 1e-9 else 0.0
        else:
            logits = -beta * deltas
            m = logits.max()
            log_z = m + math.log(float((counts * np.exp(logits - m)).sum()))
            p_model = math.exp(-beta * delta - log_z)
        w = 1.0 if mixture is None else mixture(t)
        p = w * p_model + (1 - w) / max(n_act, 1)
        total += math.log(max(p, 1e-300))
        state, grouping = after, g_new
    return total, (len(history), total, state, grouping)


NULL_PRIOR = 0.1


def _recognise(ctx: Context, k: int, beta: float, mixture=None, tag: str = '', pool=None,
               gamma: float = 0.0, null: bool = False) -> list[Scored]:
    """Rank a pool (default: `_candidate_goals`) by posterior; record the full ranking.

    The full ranked pool, with its cost, is left in ctx.resources['_pool'] so the
    runner can measure pool recall and the destination's rank.

    null: also weigh "no destination", an analyst who moves at random (beta = 0,
    prior NULL_PRIOR), against the pool's evidence (its prior-weighted mean
    likelihood). Scores become P(goal | no null) * (1 - P(null)), so the
    recogniser's confidence falls on sessions that look undirected.
    """
    if pool is None:
        goals, scans, rows, prior = _candidate_goals(ctx), None, None, None
    else:
        goals, scans, rows = pool.goals, pool.scans, pool.rows
        prior = gamma * np.log(np.asarray(pool.quality)) if gamma else None
    if not goals:
        ctx.resources['_pool'] = dict(goals=[], scans=scans, rows=rows)
        return []
    ll = loglik(ctx, goals, beta, mixture, tag)
    lp = ll + (prior if prior is not None else 0.0)
    m = lp.max()
    post = np.exp(lp - m)
    z = post.sum()
    post /= z
    scale = 1.0
    if null and len(ctx.history) > 1:
        log_prior = (prior if prior is not None else np.zeros(len(goals)))
        log_prior = log_prior - (log_prior.max() + math.log(np.exp(log_prior - log_prior.max()).sum()))
        log_ev = float(np.logaddexp.reduce(ll + log_prior))
        nf, vocab = ctx.resources['_nf'], ctx.resources['_vocab']
        key = (f'_null{tag}', id(ctx.history[1]))
        resume = ctx.resources.get(key)
        if resume is not None and resume[0] > len(ctx.history):
            resume = None
        log_null, ctx.resources[key] = _log_likelihood(ctx.history, (), nf, vocab, 0.0, None, resume)
        a = math.log(NULL_PRIOR) + log_null
        c = math.log(1 - NULL_PRIOR) + log_ev
        scale = 1.0 - 1.0 / (1.0 + math.exp(min(c - a, 700)))
    order = np.argsort(-post, kind='stable')
    ranked = [(goals[i], float(post[i]) * scale) for i in order]
    ctx.resources['_pool'] = dict(goals=[g for g, _ in ranked], scans=scans, rows=rows, p_null=1 - scale)
    return ranked[:k]


def score(ctx: Context, goals: list[Description], beta: float, mixture=None, tag: str = '',
          log_prior=None) -> list[Scored]:
    """Every goal with its posterior, best first (ties keep pool order). The prior is uniform
    unless a log prior is given (one value per goal)."""
    if not goals:
        return []
    ll = loglik(ctx, goals, beta, mixture, tag)
    if log_prior is not None:
        ll = ll + log_prior
    post = np.exp(ll - ll.max())
    post /= post.sum()
    order = np.argsort(-post, kind='stable')
    return [(goals[i], float(post[i])) for i in order]


def loglik(ctx: Context, goals: list[Description], beta: float, mixture=None, tag: str = '') -> np.ndarray:
    """Log-likelihood of the session prefix under each goal. Reads no data."""
    b = ctx.backend
    nf = ctx.resources.get('_nf') or _fields(b)
    ctx.resources['_nf'] = nf
    vocab = ctx.resources.get('_vocab') or set(b.atoms)
    ctx.resources['_vocab'] = vocab
    # Within a session the history only grows, so each goal's likelihood is extended,
    # not recomputed. The cache is keyed by the history's first steps to stay safe if
    # the resources dict is reused across sessions.
    key = (f'_ll{tag}', len(ctx.history) > 1 and id(ctx.history[1]))
    cache = ctx.resources.setdefault(key, {})
    ll = []
    for g in goals:
        resume = cache.get(g)
        if resume is not None and resume[0] > len(ctx.history):
            resume = None
        total, cache[g] = _log_likelihood(ctx.history, g, nf, vocab, beta, mixture, resume)
        ll.append(total)
    return np.array(ll)


def recog_method(proposer: str, budget: int | None, gamma: float = 0.0, null: bool = False):
    """goal_recog (beta-hat) over the pool a named proposer makes within a budget of scans.

    gamma weights the pool's data evidence as a prior: P(G) proportional to quality(G)^gamma,
    where quality is the deviation of the goal's refinements relative to the best
    alternative in the same context (WRAcc for history-free insights). It costs no scans.
    """
    from .proposal import PROPOSERS
    make = PROPOSERS[proposer]
    tag = f'hat@{proposer}'  # likelihoods depend on the goal, not the proposer: share across budgets

    def m(ctx: Context, k: int) -> list[Scored]:
        return _recognise(ctx, k, BETA_HAT, tag=tag, pool=make(ctx, budget), gamma=gamma, null=null)
    return m


def m_goal_recog(ctx: Context, k: int) -> list[Scored]:
    return _recognise(ctx, k, BETA_HAT, tag='hat')


class _Pool:
    """A fixed candidate list for `_recognise` (no scans, no data prior)."""

    def __init__(self, goals):
        self.goals, self.scans, self.rows, self.quality = goals, None, None, None


def m_goal_recog_nopeers(ctx: Context, k: int) -> list[Scored]:
    """`goal_recog` with other sessions' endpoints left out of the candidates: the refinements of
    the last five visited states and the history-free miner's top 100 only. Same beta, same
    uniform prior, same ranking. Its likelihood cache is its own (tag), so `goal_recog`'s cost
    counters do not change when both run."""
    return _recognise(ctx, k, BETA_HAT, tag='hat_nopeers', pool=_Pool(_candidate_goals(ctx, peers=False)))


def m_goal_recog_matched(ctx: Context, k: int) -> list[Scored]:
    gen = ctx.oracle_gen or {}
    if gen.get('family') == 'GR':  # the row-overlap analyst: its own likelihood (controls.py)
        from .controls import recognise_rows
        return recognise_rows(ctx, k, float(gen['row_beta']), gen.get('row_gain', 'jaccard'))
    if gen.get('family') == 'G2':
        tau = gen.get('tau', 10.0)
        return _recognise(ctx, k, math.inf, mixture=lambda t: 1 - math.exp(-t / tau), tag='g2')
    beta = float(gen.get('beta', BETA_HAT))
    return _recognise(ctx, k, beta, tag=f'g1_{beta}')
