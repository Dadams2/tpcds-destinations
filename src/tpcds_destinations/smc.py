"""Particle belief over (destination, analyst mode), with births, lattice moves and a null hypothesis.

`goal_recog` scores the current data-driven pool of up to 500 candidate goals with
one fixed analyst model. This recogniser keeps a bounded set of at most N
weighted hypotheses. Each hypothesis is a goal (a description) with a behaviour
mode:
- `b2`, `b3.87`, `b6`: Boltzmann with that beta;
- `g2`: drift then converge (greedy with probability 1 - exp(-t/10), otherwise uniform).

Hypotheses are distinct. A weight is the exact posterior given the retained
set: the uniform prior times the full-history likelihood, extended
incrementally. With a discrete hypothesis space, keeping exact weights over
distinct particles and pruning stochastically plays the role of resampling,
without duplicate particles.

At each step:
1. **Update** every retained hypothesis's likelihood with the new actions.
2. **Births:** up to N/2 goals from the current pool that are not yet held enter,
   in every mode. The pool is the one `goal_recog` uses (refinements of visited
   states, the history-free miner list, other sessions' endpoints), in its order.
3. **Moves:** from the N/4 highest-weight hypotheses, propose a lattice neighbour:
   swap a predicate (weighted by in-context deviation), add one, drop one, or
   switch mode. Neighbours enter with exact weights. This is how the belief
   reaches goals outside the pool.
4. **Prune** to N: keep the top N/2 by weight and sample the rest in proportion
   to weight, without replacement.

**No destination:** the analyst is a random walk (beta = 0) with prior 0.1,
compared with the mean likelihood of the retained hypotheses. A candidate's
score is its goal's posterior mass (summed over modes) times
(1 - P(no destination)).

Variants: `smc_32`, `smc_128`, `smc_512`; `smc_128_nonull`; `smc_128_fixedbeta`
(beta-hat only, which isolates mode inference). With N at least the pool size,
one mode, no moves and no null, a single call reproduces `goal_recog`'s
posterior (tested).
"""
from __future__ import annotations

from dataclasses import dataclass, field
import math

import numpy as np

from .methods import Context, Description, Scored, _norm
from .recognition import BETA_HAT, _candidate_goals, _fields, _log_likelihood

MODES = {'b2': (2.0, None), 'b3.87': (BETA_HAT, None), 'b6': (6.0, None), 'g2': (math.inf, 10.0)}


@dataclass(frozen=True)
class SMCConfig:
    n: int = 128
    modes: tuple[str, ...] = ('b2', 'b3.87', 'b6', 'g2')
    null_prior: float = 0.1
    moves: bool = True


@dataclass
class _State:
    hyps: dict = field(default_factory=dict)  # (goal, mode) -> (resume, log-likelihood)
    rng: np.random.Generator | None = None
    null_resume: tuple | None = None
    log_null: float = 0.0
    p_null: float = 0.0
    n_seen: int = 0
    considered: set = field(default_factory=set)  # every (goal, mode) ever evaluated


def _mixture(mode: str):
    beta, tau = MODES[mode]
    return (lambda t: 1 - math.exp(-t / tau)) if tau else None


def _extend(ctx: Context, goal, mode, resume, nf, vocab):
    if resume is not None and resume[0] > len(ctx.history):
        resume = None
    beta, _ = MODES[mode]
    total, resume = _log_likelihood(ctx.history, goal, nf, vocab, beta, _mixture(mode), resume)
    return resume, total


def _neighbour(goal: Description, ctx: Context, rng: np.random.Generator) -> Description | None:
    b = ctx.backend
    r = rng.random()

    def pick(context):
        dev = b.deviation(context)
        fixed = {a.field for a in context}
        opts = [(a, w) for a, w in dev.items() if w > 0 and a.field not in fixed]
        if not opts:
            return None
        w = np.array([x for _, x in opts])
        return opts[rng.choice(len(opts), p=w / w.sum())][0]

    if r < 0.5 and goal:  # swap one predicate
        i = rng.integers(len(goal))
        rest = goal[:i] + goal[i + 1:]
        a = pick(rest)
        return _norm(rest + (a,)) if a is not None else None
    if r < 0.8 and len(goal) < 4:  # add one
        a = pick(goal)
        return _norm(goal + (a,)) if a is not None else None
    if len(goal) >= 2:  # drop one
        i = rng.integers(len(goal))
        return goal[:i] + goal[i + 1:]
    return None


def recognise(ctx: Context, k: int, cfg: SMCConfig, tag: str) -> list[Scored]:
    b = ctx.backend
    nf = ctx.resources.get('_nf') or _fields(b)
    ctx.resources['_nf'] = nf
    vocab = ctx.resources.get('_vocab') or set(b.atoms)
    ctx.resources['_vocab'] = vocab
    key = (f'_smc{tag}', len(ctx.history) > 1 and id(ctx.history[1]))
    st: _State | None = ctx.resources.get(key)
    if st is None or st.n_seen > len(ctx.history):
        st = _State(rng=np.random.default_rng(int(ctx.rng.integers(2**31))))
        ctx.resources[key] = st
    pool = _candidate_goals(ctx)
    if not pool and not st.hyps:
        return []

    # 1. Update retained hypotheses.
    for h, (resume, _) in list(st.hyps.items()):
        st.hyps[h] = _extend(ctx, h[0], h[1], resume, nf, vocab)
    # 2. Births from the current pool.
    held = {g for g, _ in st.hyps}
    born = 0
    for g in pool:
        if born >= max(1, cfg.n // 2):
            break
        if g in held:
            continue
        for m in cfg.modes:
            st.hyps[(g, m)] = _extend(ctx, g, m, None, nf, vocab)
        held.add(g)
        born += 1
    # 3. Moves from the strongest hypotheses.
    if cfg.moves and st.hyps:
        ranked = sorted(st.hyps, key=lambda h: -st.hyps[h][1])[:max(1, cfg.n // 4)]
        for g, m in ranked:
            if len(cfg.modes) > 1 and st.rng.random() < 0.25:
                m2 = cfg.modes[st.rng.integers(len(cfg.modes))]
                if (g, m2) not in st.hyps:
                    st.hyps[(g, m2)] = _extend(ctx, g, m2, None, nf, vocab)
            nb = _neighbour(g, ctx, st.rng)
            if nb and len({a.field for a in nb}) == len(nb) and (nb, m) not in st.hyps:
                st.hyps[(nb, m)] = _extend(ctx, nb, m, None, nf, vocab)
    st.considered.update(st.hyps)
    # 4. Prune to N: the top half by weight, the rest sampled in proportion to weight.
    if len(st.hyps) > cfg.n:
        items = sorted(st.hyps.items(), key=lambda kv: (-kv[1][1], str(kv[0])))
        keep = items[:cfg.n // 2]
        rest = items[cfg.n // 2:]
        lls = np.array([v[1] for _, v in rest])
        w = np.exp(lls - lls.max())
        w = w / w.sum()
        n_more = cfg.n - len(keep)
        nz = int((w > 0).sum())
        pick = st.rng.choice(len(rest), size=min(n_more, nz), replace=False, p=w) if nz else []
        st.hyps = dict(keep + [rest[i] for i in pick])
    st.n_seen = len(ctx.history)
    if not st.hyps:
        return []

    hyps = list(st.hyps)
    ll = np.array([st.hyps[h][1] for h in hyps])
    w = np.exp(ll - ll.max())
    w /= w.sum()
    p_null = 0.0
    if cfg.null_prior > 0 and len(ctx.history) > 1:
        st.log_null, st.null_resume = _log_likelihood(ctx.history, (), nf, vocab, 0.0, None, st.null_resume)
        # Uniform prior over every hypothesis considered so far. Pruned ones had low
        # weight, so the retained sum approximates the total; averaging over the
        # retained set alone would favour goals by selection.
        log_ev = ll.max() + math.log(float(np.exp(ll - ll.max()).sum()) / len(st.considered))
        a = math.log(cfg.null_prior) + st.log_null
        c = math.log(1 - cfg.null_prior) + log_ev
        p_null = 1.0 / (1.0 + math.exp(min(c - a, 700)))
    st.p_null = p_null
    mass: dict[Description, float] = {}
    for (g, _), wi in zip(hyps, w):
        mass[g] = mass.get(g, 0.0) + float(wi)
    # Ties keep insertion order (births follow pool order), as goal_recog does.
    ranked = sorted(mass.items(), key=lambda x: -x[1])[:k]
    return [(g, m * (1 - p_null)) for g, m in ranked]


def _method(cfg: SMCConfig, tag: str):
    def m(ctx: Context, k: int) -> list[Scored]:
        return recognise(ctx, k, cfg, tag)
    return m


m_smc_32 = _method(SMCConfig(n=32), '32')
m_smc_128 = _method(SMCConfig(n=128), '128')
m_smc_512 = _method(SMCConfig(n=512), '512')
m_smc_128_nonull = _method(SMCConfig(n=128, null_prior=0.0), '128n')
m_smc_128_fixedbeta = _method(SMCConfig(n=128, modes=('b3.87',)), '128f')
