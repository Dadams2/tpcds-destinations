"""Behaviour dials (dials.py) on the seed-999 test database."""
import hashlib
import json
import math
import os
from pathlib import Path

import numpy as np
import pytest

from tpcds_destinations import dials
from tpcds_destinations.policies import Env
from tpcds_destinations.process_sim import ProcessAnalyst, gp_block, gp_settings
from tpcds_destinations.trajectories import Simulator

from test_baselines import db  # noqa: F401  (module-scoped fixture)
from test_process_sim import _model

QA = Path(__file__).resolve().parents[1] / 'profiles'  # the fitted models the runs read
# gp_block digests at process-model 758e8f6 (before the dials), seed 999, shallow-2, share 0.5, 12 sessions,
# infeasible skip, max 40 steps; tiny = test_process_sim._model
GOLDEN = {
    'tiny_None': 'a21a5d5c921d6d14d8466afb244a102fba224c7d5782f3f704ae523883281f59',
    'tiny_3.87': '9fe6efed47d9784d693eae689901b19bd6f84fd39ef14840bff522cfc787d90a',
    'tiny_inf': '193c9fb26cda271278436ff35c958e15da1073475591a4252eb29392b6cad7ae',
    'esw_None': '173f7b114542cb75bc375deb0431b24645a5b669cf2eb7dfd20bf3a443f8b490',
    'esw_3.87': '996fc19a07d41cd80663cc5fa8195db2ab9af71b0f531017c5d041a315a16412',
    'esw_inf': '2f3a36cf8ca7dfb5c0c723c1c5ae8e4e96886008e14091b4a08cf7c3554f8c6e',
    'react_None': '4ef859eea105dd10bf56f234da8c65d8d151f3e428deb9a633ec0e5a37195eb2',
    'react_3.87': 'f0535f1809485348db0750a3428b5295ada855305203c6b7cba1c922ac727fe5',
    'react_inf': '300cc7c4102edad9afca3ab265cf691dd6becad65203122678fd3e6d3881106e',
}
MODELS = {'esw': (QA / 'process-model-v2-length-lognormal/model-esw.json', 'esw'),
          'react': (QA / 'process-model-v1/model-react_ida.json', 'react_ida')}


def digest(sessions):
    h = hashlib.sha256()
    for s in sessions:
        h.update(repr((s.session_id, s.plant.plant_id if s.plant else None, s.arrival, s.endpoint,
                       [(st.action_type, st.field, st.filters, st.grouping, st.typo, st.kind) for st in s.steps]))
                 .encode())
    return h.hexdigest()


@pytest.fixture(scope='module')
def tiny(tmp_path_factory):
    p = tmp_path_factory.mktemp('model') / 'model.json'
    p.write_text(json.dumps(_model().to_json(['x'])))
    return p


def _block(db, model, profile, beta, dial=None, n=12):
    _, backend, scorer = db
    s = gp_settings(Path(model), profile, None, arm='shallow-2', directed_share=0.5, n_sessions=n,
                    infeasible='skip', max_steps=40, rationality=beta, dials=dial)
    return gp_block(backend, scorer, 999, 'unique', 0, s)


@pytest.mark.parametrize('beta', [None, 3.87, math.inf])
def test_dials_off_reproduces_gp_v2_and_beta_sessions(db, tiny, beta):
    if os.environ.get('PYTHONHASHSEED') != '0':  # session draws depend on set order; runs use PYTHONHASHSEED=0 (README)
        pytest.skip('the golden digests were taken with PYTHONHASHSEED=0')
    assert digest(_block(db, tiny, 'x', beta)) == GOLDEN[f'tiny_{beta}']
    for name, (path, profile) in MODELS.items():
        if path.exists():
            assert digest(_block(db, path, profile, beta)) == GOLDEN[f'{name}_{beta}'], name


@pytest.mark.parametrize('beta', [None, 3.87])
def test_neutral_dials_reproduce_the_sessions(db, tiny, beta):
    """gamma 0, alpha 0, stop `model`: the dials run but draw from their own stream."""
    neutral = {'gamma': 0.0, 'alpha': 0.0, 'stop': 'model'}
    assert gp_settings(tiny, 'x', None, directed_share=0.5, dials=None) == gp_settings(tiny, 'x', None,
                                                                                         directed_share=0.5, dials={})
    a, b = _block(db, tiny, 'x', beta), _block(db, tiny, 'x', beta, neutral)
    assert digest(a) == digest(b)
    assert all(s.goals == ([(0, s.plant)] if s.plant else []) and not s.events for s in b)


def _analyst(db, dial, beta=3.87, max_steps=30, model=None):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))
    return ProcessAnalyst(model or _model(), 0, sim, backend, max_steps=max_steps, infeasible='skip',
                          rationality=beta, dials=dial, plants=scorer.plants)


def _runs(db, dial, n=3, directed=True, **kw):
    _, _, scorer = db
    a = _analyst(db, dial, **kw)
    out = []
    for i in range(n):
        for j, p in enumerate(scorer.plants):
            out.append(a.run(f'{i}-{j}', p if directed else None, 0, [i, j, 77]))
    return a, out


def test_gamma_zero_never_switches_and_one_switches_every_step(db):
    _, never = _runs(db, {'gamma': 0.0})
    assert all(len(s.goals) == 1 and not s.events for s in never)
    for goal in ('unrelated', 'related'):
        _, always = _runs(db, {'gamma': 1.0, 'switch_goal': goal})
        for s in always:
            switched = ['switch:' in ''.join(st.events) for st in s.steps[1:]]
            final_ok = s.end in ('arrival', 'satisfied', 'budget')
            assert all(switched[:-1]) and (switched[-1] != final_ok if switched else True), (s.end, switched)
            assert len(s.goals) == 1 + sum(switched)
            ids = [p.plant_id for _, p in s.goals]
            assert all(a != b for a, b in zip(ids, ids[1:]))  # a switch always changes the goal
            # each step records the goal it was taken under
            for t, p in s.goals[1:]:
                if t + 1 < len(s.steps):
                    assert s.steps[t + 1].goal == p.plant_id


def test_subgoal_switching_switches_only_after_a_subgoal(db):
    _, runs = _runs(db, {'gamma': 1.0, 'switch_on': 'subgoal'})
    for s in runs:
        for t, p in s.goals[1:]:
            since, prev = next((u, q) for u, q in reversed(s.goals) if u < t)
            before = [dials.distance({a.field: a for a in st.filters}, prev) for st in s.steps[since:t]]
            assert dials.distance({a.field: a for a in s.steps[t].filters}, prev) < min(before)


def test_alpha_zero_never_adopts_and_alpha_one_adopts_some(db):
    _, off = _runs(db, {'alpha': 0.0}, directed=False)
    assert all(not s.events and not s.goals for s in off)
    a, on = _runs(db, {'alpha': 1.0}, n=6, directed=False)
    adopted = [s for s in on if any(e[1] == 'adopt' for e in s.events)]
    assert adopted, 'undirected sessions never adopted a goal at alpha 1'
    for s in adopted:
        t, p = s.goals[0]
        assert s.plant is None and t >= 0 and any(e == (t + 1, 'adopt', p.plant_id) for e in s.events)
    resp = {e[1] for s in on for e in s.events}
    assert resp <= {'noticed', 'dismiss', 'replicate', 'investigate', 'adopt', 'switch', 'satisfied', 'budget'}
    assert 'dismiss' not in resp  # alpha 1 always engages


def _gains(a, s):
    """g(t) for t = 0..len-1 under the session's (fixed) goal, recomputed from the steps."""
    return [a._gain({x.field: x for x in st.filters}, s.plant) for st in s.steps]


def _first(cond, n):
    return next((t for t in range(1, n) if cond(t)), None)


STOP_CASES = [
    ('aspiration', {'a0': 0.6, 'delta': 0.02}),
    ('frustration', {'k': 3}),
    ('mvt', {'w': 3}),
    ('cutoff', {'c': 0.2}),
]


@pytest.mark.parametrize('rule,params', STOP_CASES)
def test_each_stop_rule_stops_at_its_first_trigger(db, rule, params):
    a, runs = _runs(db, {'stop': rule, 'stop_params': params}, max_steps=25)
    fired = 0
    for s in runs:
        g = _gains(a, s)
        n = len(s.steps)
        best = np.maximum.accumulate(g)
        gained = [False] + [g[t] > best[t - 1] + 1e-12 for t in range(1, n)]
        if rule == 'aspiration':
            trig = _first(lambda t: g[t] >= params['a0'] - params['delta'] * t, n)
        elif rule == 'frustration':
            run = [0] * n
            for t in range(1, n):
                run[t] = 0 if gained[t] else run[t - 1] + 1
            trig = _first(lambda t: run[t] >= params['k'], n)
        elif rule == 'mvt':
            w = params['w']
            b = [max(g[1:t + 1]) for t in range(1, n)]  # best since step 1
            def mvt(t):
                i = t - 1
                if i < w:
                    return False
                recent, avg = (b[i] - b[i - w]) / w, (b[i] - b[0]) / i
                return recent <= 0 or recent < avg
            trig = _first(mvt, n)
        else:
            horizon = 25
            def cut(t):
                if t <= params['c'] * horizon:
                    return False
                return g[t] > max(g[1:int(params['c'] * horizon) + 1])
            trig = _first(cut, n)
        if s.end == 'satisfied':
            fired += 1
            assert s.satisfied_at == trig == n - 1, (rule, s.satisfied_at, trig, n)
        else:
            assert s.satisfied_at is None
            assert trig is None or (s.arrival is not None and trig == s.arrival), (rule, trig, s.end)
    assert fired > 0, rule


def test_model_stop_rule_keeps_the_model_ending(db, tiny):
    assert digest(_block(db, tiny, 'x', 3.87, {'stop': 'model'})) == GOLDEN['tiny_3.87']


def test_budget_grows_by_g_per_gain(db):
    for b0, g_ in ((4, 0), (4, 3), (2, 5)):
        a, runs = _runs(db, {'budget': 'green', 'budget_params': {'b0': b0, 'g': g_}}, max_steps=40)
        for s in runs:
            g = _gains(a, s)
            best = np.maximum.accumulate(g)
            gains = np.cumsum([0] + [g[t] > best[t - 1] + 1e-12 for t in range(1, len(g))])
            steps = len(s.steps) - 1
            if s.end == 'budget':
                assert steps == b0 + g_ * gains[-1]
                assert all(t < b0 + g_ * gains[t] for t in range(1, steps))
            else:
                assert s.end in ('arrival', 'infeasible', 'cap', 'stop'), s.end
                assert steps <= b0 + g_ * gains[-1]
        if g_ == 0:
            assert all(len(s.steps) - 1 <= b0 for s in runs)


def test_budget_defaults_convert_greens_rule_at_six_seconds_a_step():
    b = dials.GreenBudget()
    assert (b.b0, b.g) == (5, 3)
    assert b.exhausted(5, 0) and not b.exhausted(5, 1) and b.exhausted(8, 1)
    s = dials.GreenBudget(scale=True)
    assert s.scale(0) == pytest.approx(0.1) and s.scale(10) == 1.0


def test_a_registered_component_plugs_in(db):
    @dials.register('stop', 'test_every3')
    class Every3(dials.StopRule):
        def update(self, track, g, gained):
            return track.t >= 3
    try:
        _, runs = _runs(db, {'stop': 'test_every3'})
        assert all(s.satisfied_at == 3 or (s.arrival is not None and s.arrival <= 3) or s.end != 'satisfied'
                   for s in runs)
        assert any(s.satisfied_at == 3 for s in runs)
        assert dials.label({'stop': 'test_every3'}) == 'test_every3'
    finally:
        del dials.DIALS['stop']['test_every3']


def test_labels_and_params():
    assert dials.label(None) == 'off' and dials.label({}) == 'off'
    assert dials.label({'gamma': 0.25, 'switch_goal': 'related'}) == 'g0.25R'
    assert dials.label({'stop': 'aspiration', 'stop_params': {'a0': 0.8}}) == 'aspiration:a0=0.8'
    assert dials.parse_params('a0=0.8,k=3,scale=true') == {'a0': 0.8, 'k': 3, 'scale': True}
    assert sum(dials.DUNBAR.values()) == pytest.approx(1.0) and dials.DUNBAR['adopt'] == 0.08


def test_presets_load(tmp_path):
    for name in ('literature-base', 'theorist', 'experimenter', 'berrypicker', 'serendipitous', 'satisficer',
                 'rational-fixed', 'random'):
        d = dials.load_preset(name)
        assert Path(d['model']).exists()
    import argparse
    ap = argparse.ArgumentParser()
    dials.add_arguments(ap, prefix='--process-')
    for k in ('model', 'profile', 'rationality', 'share', 'strategy', 'max_steps', 'infeasible'):
        ap.add_argument(f'--process-{k.replace("_", "-")}')
    args = ap.parse_args(['--process-preset', 'berrypicker', '--process-gamma', '0.5'])
    dials.apply_preset(args)
    assert args.process_gamma == 0.5 and args.process_switch_goal == 'related'


def test_literature_model_runs_like_a_fitted_model(db):
    from query_data_predictor.process_model import ProcessModel
    spec = json.loads((dials.PRESETS / 'literature.json').read_text())
    m = ProcessModel.from_json(spec)
    a = _analyst(db, None, model=m, max_steps=60)
    _, _, scorer = db
    lengths = [len(a.run(f'{i}', None, int(z), [i, 3]).steps) - 1 for i in range(40) for z in range(m.n)]
    assert 4 < np.mean(lengths) < 30


def test_feasible_redraw_never_collapses_to_view_and_keeps_other_modes(db):
    """infeasible='feasible' (literature base): an infeasible kind is redrawn among feasible kinds."""
    _, backend, scorer = db
    from query_data_predictor.process_model import ProcessModel
    m = ProcessModel.from_json(json.loads((dials.PRESETS / 'literature.json').read_text()))
    sim = Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))
    a = ProcessAnalyst(m, 0, sim, backend, max_steps=40, infeasible='feasible', rationality=3.87)
    views = moves = 0
    for i in range(30):
        s = a.run(f'{i}', scorer.plants[i % len(scorer.plants)] if i % 2 else None, i % 2, [i, 9])
        moves += len(s.steps) - 1
        views += sum(st.kind == 'view' for st in s.steps)
        assert a.last['skipped'] == 0
    spec = dials.literature_action_mix('theorist')['view'] * 0.35 + dials.literature_action_mix('experimenter')['view'] * 0.65
    assert views / moves < 2 * spec  # skip mode turns infeasible pivots from an empty state into views
    # the same sessions through the dials path with neutral dials
    b = ProcessAnalyst(m, 0, sim, backend, max_steps=40, infeasible='feasible', rationality=3.87,
                       dials={'gamma': 0.0}, plants=scorer.plants)
    for i in range(10):
        p = scorer.plants[i % len(scorer.plants)] if i % 2 else None
        x, y = a.run('x', p, i % 2, [i, 9]), b.run('x', p, i % 2, [i, 9])
        assert [st.filters for st in x.steps] == [st.filters for st in y.steps]
