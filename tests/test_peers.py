"""`goal_recog_nopeers`: goal recognition without other sessions' endpoints among its candidates."""
from tpcds_destinations import recognition
from tpcds_destinations.methods import _clean, _norm
from tpcds_destinations.registry import ABLATIONS, DEFAULT, METHODS

from test_baselines import _ctx, db  # noqa: F401  (module-scoped fixture)
from test_proposal import _sessions


def test_nopeers_equals_goal_recog_without_a_crowd(db):
    _, backend, _ = db
    for s in _sessions(db, 3):
        for L in range(1, len(s.steps) + 1):
            a = METHODS['goal_recog'](_ctx(backend, s.steps[:L], L=L), 5)
            b = METHODS['goal_recog_nopeers'](_ctx(backend, s.steps[:L], L=L), 5)
            assert a == b


def test_nopeers_pool_holds_no_endpoint_that_only_peers_supply(db):
    _, backend, scorer = db
    sessions = _sessions(db, 4)
    s = sessions[0]
    # Peers' endpoints: the other sessions' last filters and every plant, as destinations they reached.
    crowd = [o.steps[-1].filters for o in sessions[1:]] + [tuple(p.atoms) for p in scorer.plants]
    for L in range(1, len(s.steps) + 1):
        bare = recognition._candidate_goals(_ctx(backend, s.steps[:L]))
        with_peers = recognition._candidate_goals(_ctx(backend, s.steps[:L], crowd=crowd))
        ctx = _ctx(backend, s.steps[:L], crowd=crowd, L=L)
        top = METHODS['goal_recog_nopeers'](ctx, 5)
        pool = ctx.resources['_pool']['goals']
        # The crowd does not reach the ablation: its pool is the pool of a session with no peers, ...
        assert set(pool) == set(bare) and len(pool) == len(bare)
        assert recognition._candidate_goals(ctx, peers=False) == bare
        # ... so anything only the peers supplied is absent, and the ranking is the peerless one.
        only_peers = set(with_peers) - set(bare)
        assert not only_peers & set(pool)
        assert top == METHODS['goal_recog'](_ctx(backend, s.steps[:L], L=L), 5)
    peers_only = {_norm(_clean(d)) for d in crowd} - set(recognition._candidate_goals(_ctx(backend, s.steps[:1])))
    assert peers_only  # the check above is not vacuous: the crowd does add candidates


def test_ablation_is_not_in_the_default_roster():
    assert 'goal_recog_nopeers' in METHODS and 'goal_recog_nopeers' in ABLATIONS
    assert 'goal_recog_nopeers' not in DEFAULT and 'goal_recog' in DEFAULT
