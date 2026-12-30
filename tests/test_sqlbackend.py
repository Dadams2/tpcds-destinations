import pytest

from tpcds_destinations import proposal
from tpcds_destinations.backend import open_db
from tpcds_destinations.data import build
from tpcds_destinations.plant import PlantConfig
from tpcds_destinations.sqlbackend import SQLBackend
from tpcds_destinations.trajectories import GenConfig, Simulator

from test_baselines import GEN, _ctx


@pytest.fixture(scope='module')
def star(tmp_path_factory):
    path = build(0.01, 999, PlantConfig(per_kind=2), tmp_path_factory.mktemp('star'), star=True)
    backend, scorer = open_db(str(path))
    return backend, scorer, SQLBackend(path)


def test_sql_marginals_equal_bitmap_marginals(star):
    backend, scorer, sql = star
    assert sql.n == backend.n
    contexts = [()] + [tuple(p.context) for p in scorer.plants[:4]] + [tuple(p.atoms) for p in scorer.plants[:4]]
    for c in contexts:
        n1, m1 = backend.marginals(c)
        n2, m2 = sql.marginals(c)
        assert n1 == n2
        assert {a: k for a, k in m1.items() if k} == {a: k for a, k in m2.items() if k}
        assert backend.deviation(c) == pytest.approx(sql.deviation(c))


def test_proposers_make_the_same_pool_on_either_backend(star):
    backend, scorer, sql = star
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    s = sim.run('x', scorer.plants[0], GenConfig(**{**GEN, 'family': 'G1', 'beta': 3.87}), [1, 2])
    L = min(4, len(s.steps))
    for name in ('P0', 'P1'):
        a = proposal.PROPOSERS[name](_ctx(backend, s.steps[:L]), 8)
        b = proposal.PROPOSERS[name](_ctx(sql, s.steps[:L]), 8)
        assert a.goals == b.goals
        assert a.scans == b.scans
    assert sql.rows_read > 0 and sql.cost.seconds > 0
