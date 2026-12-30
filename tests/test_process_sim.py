import numpy as np

from query_data_predictor.exploration_logs import annotate
from query_data_predictor.process_model import ACT, ACTIONS, SIZE_IN, ProcessModel
from tpcds_destinations.policies import Env
from tpcds_destinations.process_sim import COARSE, ProcessAnalyst, to_raw
from tpcds_destinations.trajectories import Simulator

from test_baselines import db  # noqa: F401  (module-scoped fixture)


def _model() -> ProcessModel:
    """Strategy 0 adds and drops toward its target; strategy 1 looks at the same display and stops."""
    m = ProcessModel(1, 1, channels=['progress'], strategies=2)
    m.pi = np.array([[0.5, 0.5]])
    m.A = np.array([[[1.0, 0.0], [0.0, 1.0]]])
    act = np.full((2, len(SIZE_IN), len(ACTIONS), len(ACTIONS)), 1e-9)
    act[0, :, :, ACT['add']] = 0.85
    act[0, :, :, ACT['drop']] = 0.1
    act[0, :, :, ACT['stop']] = 0.05
    act[1, :, :, ACT['view']] = 0.5
    act[1, :, :, ACT['stop']] = 0.5
    m.act = act / act.sum(3, keepdims=True)
    m.emit = {'progress': np.array([[0.9, 0.05, 0.05], [0.0, 1.0, 0.0]])}
    return m


def _analyst(db):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))
    return ProcessAnalyst(_model(), 0, sim, backend, max_steps=30)


def test_process_analyst_is_deterministic_and_navigators_arrive(db):
    _, backend, scorer = db
    runs = [[_analyst(db).run('x', p, 0, [i, 1]) for i, p in enumerate(scorer.plants)] for _ in range(2)]
    assert [s.steps for s in runs[0]] == [s.steps for s in runs[1]]
    assert any(s.arrival is not None for s in runs[0])
    for s in runs[0]:
        assert all(st.kind == 'start' or st.action_type == COARSE[st.kind] for st in s.steps)
    viewer = _analyst(db).run('v', scorer.plants[0], 1, [0, 2])
    assert viewer.arrival is None and all(st.kind in ('start', 'view') for st in viewer.steps)


def test_generated_sessions_read_back_in_the_log_vocabulary(db):
    _, backend, scorer = db
    s = _analyst(db).run('x', scorer.plants[0], 0, [0, 3])
    df = annotate([to_raw(s, backend, 'gp', scale=True)])
    kinds = [st.kind for st in s.steps]
    read = df.action.tolist()
    assert read[0] == 'start' and read[-1] == 'stop' and len(read) == len(kinds) + 1
    # a move that returns to a state seen earlier reads as a backtrack
    assert all(r == k or r == 'backtrack' for k, r in zip(kinds[1:], read[1:]))


def test_semimarkov_length_caps_the_session(db):
    from query_data_predictor.process_model import LengthModel
    _, backend, scorer = db
    a = _analyst(db)
    a.m.act[..., ACT['stop']] = 0.0  # semi-Markov: the modes never stop; the drawn length does
    a.m.act /= a.m.act.sum(-1, keepdims=True)
    a.m.length = LengthModel('lognormal', 1, 2)
    a.m.length.theta[:] = [np.log(4.0), np.log(0.01)]  # length 4: the start and three moves
    s = a.run('x', None, 1, [0, 4])
    assert len(s.steps) == 4 and all(st.kind in ('start', 'view') for st in s.steps)


def test_v2_settings_sweep_the_directed_share(tmp_path):
    import json
    from tpcds_destinations.process_sim import LENGTH_MODEL, gp_settings, load_depths, profile_model
    (tmp_path / 'model.json').write_text(json.dumps({'strategies': 3}))
    (tmp_path / 'directed.json').write_text(json.dumps({'sources': {'esw': {'depths_all': [3, 1]}}}))
    out = gp_settings(tmp_path / 'model.json', 'esw', None, arm='shallow', depths_file=tmp_path / 'directed.json',
                      directed_share=0.25, n_sessions=50)
    assert out['process_shares'] == [0.25] * 3 and out['process_depths'] == [0.75, 0.25]
    assert out['process_n'] == 50 and 'process_max_steps' not in out
    assert load_depths(tmp_path / 'directed.json', 'esw') == [0.75, 0.25]
    assert LENGTH_MODEL['esw'] == 'semimarkov' and LENGTH_MODEL['react_ida'] == 'geometric'
    assert profile_model('esw', tmp_path / 'g', tmp_path / 's') == tmp_path / 's' / 'model-esw.json'


def test_infeasible_actions_are_skipped_or_end_the_session(db):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))
    m = _model()
    m.act[1] = 1e-9
    m.act[1, :, :, ACT['drop']] = 0.9  # strategy 1 drops from an empty state: never possible
    m.act[1, :, :, ACT['stop']] = 0.1
    m.act /= m.act.sum(3, keepdims=True)
    skip = ProcessAnalyst(m, 0, sim, backend, max_steps=30, infeasible='skip')
    s = skip.run('x', None, 1, [0, 5])
    assert len(s.steps) > 1 and all(st.kind in ('start', 'view') for st in s.steps)
    assert skip.last['skipped'] == len(s.steps) - 1 and not skip.last['ended_infeasible']
    end = ProcessAnalyst(m, 0, sim, backend, max_steps=30, infeasible='end')
    s = end.run('x', None, 1, [0, 5])
    assert len(s.steps) == 1 and end.last['ended_infeasible']


def _directed_runs(db, **kw):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))
    a = ProcessAnalyst(_model(), 0, sim, backend, max_steps=30, infeasible='skip', **kw)
    return [a.run('x', p, 0, [i, 1]) for i, p in enumerate(scorer.plants)]


def test_rationality_none_is_the_label_following_analyst(db):
    """beta None reproduces the GP v2 analyst exactly, directly and through gp_settings/gp_block."""
    plain = _directed_runs(db)
    none = _directed_runs(db, rationality=None)
    assert [(s.steps, s.arrival) for s in plain] == [(s.steps, s.arrival) for s in none]
    assert any(a.steps != b.steps for a, b in zip(_directed_runs(db, rationality=0.0), plain))  # the dial acts


def test_gp_block_without_rationality_matches_explicit_none(db, tmp_path):
    import json
    from tpcds_destinations.process_sim import gp_block, gp_settings
    _, backend, scorer = db
    spec = _model().to_json(['x'])
    (tmp_path / 'model.json').write_text(json.dumps(spec))
    base = gp_settings(tmp_path / 'model.json', 'x', None, directed_share=0.5, n_sessions=6, infeasible='skip')
    assert 'process_rationality' not in base
    with_none = gp_settings(tmp_path / 'model.json', 'x', None, directed_share=0.5, n_sessions=6, infeasible='skip',
                            rationality=None)
    assert with_none == base
    assert gp_settings(tmp_path / 'model.json', 'x', None, directed_share=0.5, rationality=float('inf'))[
        'process_rationality'] == float('inf')
    a, b = gp_block(backend, scorer, 999, 'unique', 0, base), gp_block(backend, scorer, 999, 'unique', 0, with_none)
    assert [s.steps for s in a] == [s.steps for s in b]


def _choices(db, beta, target_plant, n=400, label='farther'):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))
    a = ProcessAnalyst(_model(), 0, sim, backend, rationality=beta)
    target = {x.field: x for x in target_plant.atoms}
    state = {}
    moves = a._moves('add', state, None, [state], target, np.random.default_rng(0))
    rng = np.random.default_rng(5)
    picks = [a._choose(moves, label, state, None, target, rng) for _ in range(n)]
    return a, moves, target, picks


def test_greedy_rationality_never_takes_a_worse_move(db):
    _, _, scorer = db
    for plant in scorer.plants[:3]:
        a, moves, target, picks = _choices(db, float('inf'), plant, n=50)
        d = [a.sim._distance(s, g, target) for s, g, _ in moves]
        assert all(a.sim._distance(s, g, target) == min(d) for s, g, _ in picks)
    # also on a state where some moves get farther: from one target predicate, add/drop
    plant = scorer.plants[0]
    a, _, target, _ = _choices(db, float('inf'), plant, n=1)
    f0, t0 = next(iter(target.items()))
    state = {f0: t0}
    rng = np.random.default_rng(1)
    for kind in ('add', 'drop', 'pivot'):
        moves = a._moves(kind, state, None, [{}, state], target, rng)
        if not moves:
            continue
        best = min(a.sim._distance(s, g, target) for s, g, _ in moves)
        for _ in range(30):
            s, g, _ = a._choose(moves, 'farther', state, None, target, rng)
            assert a.sim._distance(s, g, target) == best


def test_zero_rationality_ignores_the_target_and_the_label(db):
    _, _, scorer = db
    p0, p1 = scorer.plants[0], scorer.plants[-1]
    a, moves, t0, picks0 = _choices(db, 0.0, p0, label='closer')
    _, _, t1, picks1 = _choices(db, 0.0, p1, label='farther')
    assert picks0 == picks1  # the same rng stream picks the same moves whatever the target and label
    # uniform: every move about equally often (chi-square-like bound on the counts)
    index = {repr(m): i for i, m in enumerate(moves)}
    counts = np.bincount([index[repr(m)] for m in picks0], minlength=len(moves))
    assert counts.max() <= 400 / len(moves) * 3 + 5
    # whereas a finite positive beta prefers closer moves
    a, moves, t, picks = _choices(db, 5.0, p0, label='farther')
    d0 = a.sim._distance({}, None, t)
    closer = np.mean([a.sim._distance(s, g, t) < d0 for s, g, _ in picks])
    base = np.mean([a.sim._distance(s, g, t) < d0 for s, g, _ in moves])
    assert closer > base
