import json
import math

import duckdb
import numpy as np
import pandas as pd
import pytest

from query_data_predictor.react_ida_gonogo import Atom
from tpcds_destinations import run
from tpcds_destinations.backend import open_db
from tpcds_destinations.data import build, load_manifest
from tpcds_destinations.methods import METHODS, Context
from tpcds_destinations.plant import PlantConfig
from tpcds_destinations.schema import FACT_SQL, description_mask, where_sql
from tpcds_destinations.trajectories import GenConfig, Simulator, Step

SF, SEED, CONFIG = 0.01, 999, PlantConfig(per_kind=2)


@pytest.fixture(scope='module')
def db(tmp_path_factory):
    root = tmp_path_factory.mktemp('tpcds')
    path = build(SF, SEED, CONFIG, root)
    backend, scorer = open_db(str(path))
    return path, backend, scorer


@pytest.fixture(scope='module')
def facts(db):
    return pd.read_parquet(db[0] / 'facts.parquet').set_index('row_id')


@pytest.fixture(scope='module')
def unplanted():
    con = duckdb.connect()
    con.execute('INSTALL tpcds; LOAD tpcds')
    con.execute(f'CALL dsdgen(sf={SF})')
    return con, con.execute(FACT_SQL).df()


def test_build_is_deterministic(db, tmp_path):
    path, _, _ = db
    again = build(SF, SEED, CONFIG, tmp_path)
    a, b = load_manifest(path)[0], load_manifest(again)[0]
    assert a['facts_sha256'] == b['facts_sha256']
    assert a['plants'] == b['plants']


def test_planting_keeps_referential_integrity_and_only_touches_fact_rows(db, facts, unplanted):
    path, backend, scorer = db
    con, before = unplanted
    assert len(facts) == len(before)
    # Every planted demographics key exists, so each row still joins to its dimensions.
    for col, n_attr in (('cd_gender', 'ss_cdemo_sk'), ('hd_buy_potential', 'ss_hdemo_sk')):
        keyed = before[n_attr].notna().to_numpy()
        assert facts[col].notna().to_numpy()[keyed].all()
    # Context attributes are never edited.
    con.register('f', before)
    from tpcds_destinations.schema import WIDE_SQL
    orig = con.execute(WIDE_SQL.format(fact='f')).df().set_index('row_id')
    for col in ('i_category', 'i_class', 'd_year', 'ca_state', 'c_birth_month', 'ss_quantity'):
        pd.testing.assert_series_equal(orig[col], facts[col], check_dtype=False)


def test_each_plant_is_present_and_strongest_in_its_context(db, facts):
    path, _, scorer = db
    manifest = load_manifest(path)[0]
    assert len(scorer.plants) == 4 * CONFIG.per_kind
    assert manifest['final_oracle_ranks'] == [1] * len(scorer.plants)
    for p in scorer.plants:
        ctx = description_mask(facts, p.context)
        ext = description_mask(facts, p.atoms)
        assert ext.sum() == p.extension_rows > 0
        assert ext[ctx].mean() > description_mask(facts, p.pattern).mean()


def test_compositional_swaps_keep_context_marginals(db, facts, unplanted):
    path, _, scorer = db
    con, before = unplanted
    from tpcds_destinations.schema import WIDE_SQL
    con.register('f2', before)
    orig = con.execute(WIDE_SQL.format(fact='f2')).df().set_index('row_id')
    comps = [p for p in scorer.plants if p.kind == 'compositional']
    assert comps
    for p in comps:
        # Later plants may edit overlapping rows, so compare on rows only this plant's context touches.
        ctx = description_mask(facts, p.context)
        b = p.pattern[1].field
        assert (orig.loc[ctx, b].value_counts().sort_index()
                == facts.loc[ctx, b].value_counts().sort_index()).all()


def test_batch_jaccard_matches_pandas(db, facts):
    _, backend, scorer = db
    p = scorer.plants[0]
    cands = [tuple(p.atoms), tuple(p.context), (p.context[0],), (Atom('cd_gender', 'eq', 'F'),)]
    got = scorer.jaccard(cands, tuple(p.atoms))
    t = description_mask(facts, p.atoms)
    for c, j in zip(cands, got):
        m = description_mask(facts, c)
        assert j == pytest.approx((m & t).sum() / (m | t).sum())


def test_marginals_and_samples_match_direct_evaluation(db, facts):
    _, backend, scorer = db
    p = scorer.plants[0]
    ctx = tuple(p.context)
    n_ctx, counts = backend.marginals(ctx)
    in_ctx = description_mask(facts, ctx)
    assert n_ctx == in_ctx.sum()
    rng = np.random.default_rng(0)
    for i in rng.choice(len(backend.atoms), size=40, replace=False):
        a = backend.atoms[i]
        assert counts.get(a, 0) == (in_ctx & description_mask(facts, [a])).sum(), a
    s1 = backend.sample(ctx, seed=3, limit=10)
    assert s1.index.equals(backend.sample(ctx, seed=3, limit=10).index)
    assert description_mask(s1, ctx).all() and len(s1) == min(10, n_ctx)
    con = duckdb.connect()
    con.register('facts', facts.reset_index())
    assert con.execute(f'SELECT count(*) FROM facts WHERE {where_sql(ctx)}').fetchone()[0] == n_ctx


def test_greedy_simulator_reaches_target_in_minimal_steps(db):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    for i, p in enumerate(scorer.plants):
        s = sim.run('t', p, GenConfig(beta=math.inf, p_back=0, p_typo=0), [1, i])
        assert s.arrival is not None and s.arrival <= len(p.atoms)


def test_random_walk_ignores_the_target(db):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    a = sim.run('a', scorer.plants[0], GenConfig(beta=0.0, max_steps=6), [5])
    b = sim.run('b', scorer.plants[1], GenConfig(beta=0.0, max_steps=6), [5])
    assert [s.filters for s in a.steps[:5]] == [s.filters for s in b.steps[:5]]


def test_methods_see_no_plants_and_only_the_prefix(db):
    _, backend, scorer = db
    assert not hasattr(backend, 'plants')
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    s = sim.run('x', scorer.plants[0], GenConfig(family='G2', max_steps=12), [3])
    junk = [Step('filter', 'cd_gender', (Atom('cd_gender', 'eq', 'M'),), ())] * 3
    for name, fn in METHODS.items():
        for L in range(1, len(s.steps)):
            a = fn(Context(backend, s.steps[:L], [], np.random.default_rng([L])), 5)
            b = fn(Context(backend, (s.steps[:L] + junk)[:L], [], np.random.default_rng([L])), 5)
            assert a == b, (name, L)


def test_runner_end_to_end_and_never_overwrites(db, tmp_path):
    path, _, _ = db
    out = tmp_path / 'out'
    argv = ['--output', str(out), '--sf', str(SF), '--seeds', str(SEED), '--per-kind', '2', '--n-null', '1',
            '--betas', 'inf', '--families', 'G1', 'G2', '--sharing', 'unique', '--max-steps', '8',
            '--max-sessions', '3', '--workers', '2', '--rankers', 'predicate_match', 'value_profile',
            '--data-root', str(path.parent)]
    assert run.main(argv) == 0
    points = pd.read_csv(out / 'points.csv.gz')
    assert set(points.group) == {'search', 'ranker'}
    search = points[points.group == 'search']
    assert search.jk.between(0, 1).all()
    arrived = search[search.arrived]
    assert (arrived.observed < arrived.arrival).all()
    assert (out / 'summary.md').exists()
    assert run.main(argv) == 1
