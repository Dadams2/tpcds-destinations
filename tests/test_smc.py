import math

import numpy as np
import pytest

from tpcds_destinations import recognition, smc
from tpcds_destinations.trajectories import GenConfig, Simulator

from test_baselines import GEN, _ctx, db  # noqa: F401  (module-scoped fixture)


def _session(db, beta, seed, family='G1', plant=True):
    """beta = 0 with plant=False is a benchmark null session: a random walk to max_steps."""
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    return sim.run('s', scorer.plants[seed % len(scorer.plants)] if plant else None,
                   GenConfig(**{**GEN, 'family': family, 'beta': beta, 'p_back': 0, 'p_typo': 0}), [seed, 7])


def _roll(backend, steps, method):
    res, out = {}, []
    for L in range(1, len(steps) + 1):
        ctx = _ctx(backend, steps[:L], resources=res, L=L)
        out.append(method(ctx, 5))
        res = ctx.resources
    return out, res


def test_exhaustive_single_mode_smc_reproduces_goal_recognition(db):
    _, backend, _ = db
    cfg = smc.SMCConfig(n=10**6, modes=('b3.87',), null_prior=0.0, moves=False)
    for seed in range(3):
        s = _session(db, 3.87, seed)
        for L in (2, len(s.steps)):
            a = recognition.m_goal_recog(_ctx(backend, s.steps[:L], L=L), 5)
            b = smc.recognise(_ctx(backend, s.steps[:L], L=L), 5, cfg, 'x')
            assert [g for g, _ in a] == [g for g, _ in b]
            assert [x for _, x in a] == pytest.approx([x for _, x in b])


def test_incremental_smc_is_deterministic(db):
    _, backend, _ = db
    s = _session(db, 3.87, 4)
    assert _roll(backend, s.steps, smc.m_smc_32)[0] == _roll(backend, s.steps, smc.m_smc_32)[0]


def _p_null(db, beta, seed, plant=True):
    _, backend, _ = db
    s = _session(db, beta, seed, plant=plant)
    _, res = _roll(backend, s.steps, smc.m_smc_32)
    states = [v for k, v in res.items() if isinstance(k, tuple) and k[0] == '_smc32']
    return max(states, key=lambda st: st.n_seen).p_null


def test_null_posterior_separates_random_walks_from_greedy_analysts(db):
    rand = [_p_null(db, 0.0, i, plant=False) for i in range(8)]
    greedy = [_p_null(db, math.inf, i) for i in range(8)]
    # Random walks that add filters are explained by refinements of the states they
    # visited, so many look goal-directed; the null separates, it does not settle.
    assert np.mean(rand) > 0.2
    assert np.mean(greedy) < 0.01
