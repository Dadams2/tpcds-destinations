import math

import pytest

from tpcds_destinations import proposal, recognition
from tpcds_destinations.registry import BUDGETS, METHODS
from tpcds_destinations.trajectories import GenConfig, Simulator

from test_baselines import GEN, _ctx, db  # noqa: F401  (module-scoped fixture)


def _sessions(db, n=4, family='G1'):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    return [sim.run('p', scorer.plants[i % len(scorer.plants)],
                    GenConfig(**{**GEN, 'family': family, 'beta': 3.87}), [i, 3]) for i in range(n)]


def test_unlimited_p0_is_the_goal_recognition_pool_and_ranking(db):
    _, backend, _ = db
    for s in _sessions(db):
        for L in range(1, len(s.steps) + 1):
            crowd = [s.steps[-1].filters]
            assert proposal.recent_states(_ctx(backend, s.steps[:L], crowd=crowd)).goals == \
                recognition._candidate_goals(_ctx(backend, s.steps[:L], crowd=crowd))
            a = METHODS['goal_recog'](_ctx(backend, s.steps[:L], L=L), 5)
            b = METHODS['recog@P0'](_ctx(backend, s.steps[:L], L=L), 5)
            assert a == b


def test_ledger_respects_the_budget_and_charges_cache_hits(db):
    _, backend, _ = db
    s = _sessions(db, 1)[0]
    L = len(s.steps)
    full = proposal.recent_states(_ctx(backend, s.steps[:L]))
    for b in BUDGETS[:3]:
        p = proposal.recent_states(_ctx(backend, s.steps[:L]), b)
        assert p.scans <= b
        assert set(p.goals) <= set(full.goals) | set(g for g in p.goals if p.sources[p.goals.index(g)] == 'generic')
    # The same call again hits the backend's cache but is charged the same.
    again = proposal.recent_states(_ctx(backend, s.steps[:L]))
    assert again.scans == full.scans and full.scans > 0
    led = proposal.Ledger(backend, 1)
    assert led.deviation(()) is not None and led.deviation(()) is not None  # repeat within a call is free
    assert led.deviation(tuple(backend.atoms[:1])) is None and led.scans == 1


def test_null_hypothesis_scales_scores_and_separates_random_from_greedy(db):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    cfg = GenConfig(**{**GEN, 'family': 'G1', 'p_back': 0, 'p_typo': 0})
    p_null = {}
    for name, beta, plant in (('random', 0.0, None), ('greedy', math.inf, scorer.plants[0])):
        vals = []
        for i in range(6):
            s = sim.run('n', plant if plant is None else scorer.plants[i % len(scorer.plants)],
                        GenConfig(**{**cfg.__dict__, 'beta': beta}), [i, 8])
            ctx = _ctx(backend, s.steps[:max(2, len(s.steps) - 1)])
            with_null = METHODS['recog@P0:B32:n'](ctx, 5)
            vals.append(ctx.resources['_pool']['p_null'])
            plain = METHODS['recog@P0:B32'](_ctx(backend, s.steps[:max(2, len(s.steps) - 1)]), 5)
            assert [g for g, _ in with_null] == [g for g, _ in plain]
            assert with_null[0][1] == pytest.approx(plain[0][1] * (1 - vals[-1]))
        p_null[name] = sum(vals) / len(vals)
    assert p_null['random'] > p_null['greedy'] + 0.1


def test_recogniser_leaves_its_ranked_pool_for_the_runner(db):
    _, backend, _ = db
    s = _sessions(db, 1)[0]
    ctx = _ctx(backend, s.steps[:2])
    top = METHODS['recog@P0:B8'](ctx, 5)
    pool = ctx.resources['_pool']
    assert pool['scans'] <= 8 and pool['goals'][:len(top)] == [g for g, _ in top]
    assert not math.isnan(pool['rows'])
