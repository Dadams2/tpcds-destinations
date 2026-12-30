import pickle

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

from tpcds_destinations import proposal, rerank
from tpcds_destinations.recognition import BETA_HAT, loglik
from tpcds_destinations.trajectories import GenConfig, Simulator

from test_baselines import GEN, _ctx, db  # noqa: F401  (module-scoped fixture)


def _session(db, seed=0):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    return sim.run('r', scorer.plants[seed % len(scorer.plants)], GenConfig(**{**GEN, 'family': 'G1', 'beta': 3.87}),
                   [seed, 4])


def test_features_use_only_the_prefix_and_leave_out_planter_shape(db):
    _, backend, _ = db
    s = _session(db)
    L = max(2, len(s.steps) - 1)
    ctx = _ctx(backend, s.steps[:L])
    pool = proposal.frontier(ctx, 8)
    X = rerank.features(ctx.history, pool.goals, pool.sources, loglik(ctx, pool.goals, BETA_HAT), pool.quality)
    assert list(X.columns) == rerank.FEATURES and len(X) == len(pool.goals)
    assert 'n_atoms' not in X and 'max_depth' not in X
    assert X['post'].max() == 0 and X['rank'].min() == 0
    junk = list(s.steps[:L]) + list(s.steps[:2])
    ctx2 = _ctx(backend, junk[:L])
    Y = rerank.features(ctx2.history, pool.goals, pool.sources, loglik(ctx2, pool.goals, BETA_HAT), pool.quality)
    assert X.equals(Y)


def test_reranker_method_ranks_the_whole_pool_with_a_saved_model(db, tmp_path, monkeypatch):
    _, backend, _ = db
    rng = np.random.default_rng(0)
    X = np.c_[rng.normal(size=(200, len(rerank.FEATURES)))]
    import pandas as pd
    df = pd.DataFrame(X, columns=rerank.FEATURES)
    model = HistGradientBoostingClassifier(max_iter=5).fit(df, (df['logq'] > 0).astype(int))
    path = tmp_path / 'model.pkl'
    path.write_bytes(pickle.dumps(model))
    monkeypatch.setenv('TPCDS_RERANK_MODEL', str(path))
    s = _session(db, 1)
    ctx = _ctx(backend, s.steps[:max(2, len(s.steps) - 1)])
    out = rerank.rerank_method('P1', 8)(ctx, 5)
    pool = ctx.resources['_pool']
    assert len(out) <= 5 and pool['goals'][:len(out)] == [g for g, _ in out]
    scores = [p for _, p in out]
    assert scores == sorted(scores, reverse=True)
