"""Controls for goal recognition: the pool ranked by predicate overlap, and the row-overlap analyst."""
import dataclasses
import math

import numpy as np
import pandas as pd
import pytest

from query_data_predictor.react_ida_gonogo import Atom
from tpcds_destinations import controls, recognition, run
from tpcds_destinations.methods import Context
from tpcds_destinations.policies import Env, row_gains
from tpcds_destinations.registry import CONTROLS, DEFAULT, GROUP, METHODS
from tpcds_destinations.trajectories import GenConfig, Simulator, Step

from test_baselines import GEN, SEED, SF, db  # noqa: F401  (module-scoped fixture)


def _sim(db):
    _, backend, scorer = db
    return Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))


def _ctx(backend, steps, crowd=(), resources=None, oracle_gen=None):
    return Context(backend, list(steps), list(crowd), np.random.default_rng([0]),
                   oracle_gen=oracle_gen, resources={} if resources is None else resources)


# ------------------------------------------------------------------ pool_overlap

def test_overlap_scores_by_hand():
    a, b, c, d = (Atom(f, 'eq', 'x') for f in 'abcd')
    states = [frozenset({a, b}), frozenset({a}), frozenset()]  # latest first
    goals = [(a, b, c), (a,), (c, d), (a, b)]
    jac = controls.overlap_scores(goals, states, 'jaccard', 0.5)
    assert jac == pytest.approx([2 / 3 + 0.5 * 1 / 3, 1 / 2 + 0.5 * 1.0, 0.0, 1.0 + 0.5 * 1 / 2])
    assert controls.overlap_scores(goals, states, 'count', 1.0) == pytest.approx([3, 2, 0, 3])
    assert controls.overlap_scores(goals, states, 'precision', 0.5) == pytest.approx(
        [2 / 3 + 0.5 / 3, 1 + 0.5, 0, 1 + 0.5 / 2])
    # decay 0 reads the latest state only
    assert controls.overlap_scores(goals, states, 'jaccard', 0.0) == pytest.approx([2 / 3, 1 / 2, 0, 1])
    with pytest.raises(ValueError):
        controls.overlap_scores(goals, states, 'cosine', 0.5)


def test_visited_states_skip_typos_and_keep_repeats():
    a, b = Atom('cd_gender', 'eq', 'M'), Atom('d_year', 'eq', '2000')
    typo = Atom('d_year', 'eq', '~typo~')
    steps = [Step('start', None, (), ()), Step('filter', 'cd_gender', (a,), ()),
             Step('filter', 'd_year', (a, typo), (), typo=True), Step('group', 'd_year', (a,), ('d_year',)),
             Step('filter', 'd_year', (a, b), ())]
    assert controls.visited_states(steps) == [frozenset({a, b}), frozenset({a}), frozenset({a})]


def test_pool_overlap_ranks_goal_recogs_pool_and_never_calls_the_likelihood(db, monkeypatch):
    _, backend, scorer = db
    sim = _sim(db)
    crowd = [tuple(p.atoms) for p in scorer.plants[1:3]]
    checked = 0
    for i, plant in enumerate(scorer.plants[:4]):
        s = sim.run('x', plant, GenConfig(**{**GEN, 'family': 'G1', 'beta': 4.0}), [i, 21])
        for L in range(len(s.steps)):
            res = {}
            METHODS['goal_recog'](_ctx(backend, s.steps[:L + 1], crowd, res), 5)
            recog_pool = res.pop('_pool')['goals']
            evals = recognition.EVALS[0]
            with monkeypatch.context() as mp:  # any call into the likelihood fails the test
                for name in ('_log_likelihood', 'log_likelihood', 'loglik', '_recognise', 'score',
                             '_delta_table', '_action_delta'):
                    mp.setattr(recognition, name, lambda *a, **k: pytest.fail('likelihood called'))
                for name in ['pool_overlap'] + list(controls.VARIANTS):
                    res = {}
                    ctx = _ctx(backend, s.steps[:L + 1], crowd, res)
                    top = METHODS[name](ctx, 5)
                    ranked = res['_pool']['goals']
                    # the same candidates as goal_recog, and as _candidate_goals builds
                    assert set(ranked) == set(recog_pool) and len(ranked) == len(recog_pool), (name, L)
                    assert [d for d, _ in top] == ranked[:5]
                    if name == 'pool_overlap':
                        pool = recognition._candidate_goals(ctx)
                        scores = dict(zip(pool, controls.overlap_scores(pool, controls.visited_states(ctx.history))))
                        assert [x for _, x in top] == [scores[d] for d, _ in top]
                        assert all(scores[x] >= scores[y] for x, y in zip(ranked, ranked[1:]))
                        # ties keep the pool's order
                        for x, y in zip(ranked, ranked[1:]):
                            if scores[x] == scores[y]:
                                assert pool.index(x) < pool.index(y)
                        checked += len(ranked) > 5
            assert recognition.EVALS[0] == evals
    assert checked > 5


def test_controls_run_only_when_named():
    assert 'pool_overlap' in METHODS and GROUP['pool_overlap'] == 'trajectory'
    assert not set(CONTROLS) & set(DEFAULT)
    assert controls.SIM in controls.SIMS and f'pool_overlap@{controls.SIM}:{controls.DECAY:g}' in CONTROLS
    assert 'goal_recog' in DEFAULT and 'insight_generic' in DEFAULT


# ------------------------------------------------------------------ GR, the row-overlap analyst

GR = {**GEN, 'family': 'GR', 'row_beta': 60.0, 'max_steps': 25}


def test_row_overlap_analyst_is_deterministic_under_a_seed_and_reaches_destinations(db):
    _, _, scorer = db
    for gain in ('jaccard', 'log'):
        cfg = GenConfig(**{**GR, 'row_gain': gain, 'row_beta': 60.0 if gain == 'jaccard' else 3.0})
        runs = [[_sim(db).run('x', p, cfg, [i, 9]) for i, p in enumerate(scorer.plants)] for _ in range(2)]
        assert [s.steps for s in runs[0]] == [s.steps for s in runs[1]]
        assert [s.arrival for s in runs[0]] == [s.arrival for s in runs[1]]
        assert any(s.arrival is not None for s in runs[0]), gain
        other = [_sim(db).run('x', p, cfg, [i, 10]) for i, p in enumerate(scorer.plants)]
        assert [s.steps for s in other] != [s.steps for s in runs[0]]
    null = _sim(db).run('n', None, GenConfig(**GR), [1, 9])
    assert null.arrival is None and len(null.steps) == GR['max_steps'] + 1


def test_g1_and_g2_sessions_do_not_depend_on_the_row_overlap_settings(db):
    _, _, scorer = db
    for fam in ('G1', 'G2'):
        base = GenConfig(**{**GEN, 'family': fam, 'beta': 3.87})
        changed = dataclasses.replace(base, row_beta=75.0, row_gain='log')
        for i, p in enumerate(scorer.plants[:4] + [None]):
            a = _sim(db).run('x', p, base, [i, 4])
            b = _sim(db).run('x', p, changed, [i, 4])
            assert a.steps == b.steps and a.arrival == b.arrival and a.endpoint == b.endpoint


def test_row_overlap_gain_is_the_change_in_row_jaccard_and_drives_the_choice(db):
    """The gains are Jaccard differences against the destination's rows; at a high temperature the
    analyst takes a move of maximal gain; the predicate distance is not what it follows."""
    _, backend, scorer = db
    sim = _sim(db)
    plant = scorer.plants[0]
    target = {a.field: a for a in plant.atoms}
    cfg = GenConfig(**{**GR, 'p_back': 0.0, 'p_typo': 0.0, 'row_beta': 1e6})
    acts, gains = row_gains(sim, {}, None, target, plant, cfg)
    t = backend.mask(plant.atoms)
    base = t.sum() / backend.n
    for i in list(np.argsort(-gains)[:3]) + [0, len(acts) // 2]:
        kind, x = acts[i]
        m = backend.mask((x,)) if kind == 'filter' else np.ones(backend.n, bool)
        assert gains[i] == pytest.approx((m & t).sum() / (m | t).sum() - base)
    assert all(g == pytest.approx(0.0) for (kind, _), g in zip(acts, gains) if kind == 'group')
    s = sim.run('x', plant, cfg, [0, 3])
    state, grouping = {}, None
    for step in s.steps[1:]:
        acts, gains = row_gains(sim, state, grouping, target, plant, cfg)
        after = {a.field: a for a in step.filters}
        taken = (('group', step.grouping[0]) if step.action_type == 'group' else
                 ('relax', step.field) if step.action_type == 'relax' else ('filter', after[step.field]))
        assert gains[acts.index(taken)] == pytest.approx(gains.max())
        state, grouping = after, step.grouping[0] if step.action_type == 'group' else None
    assert s.arrival is not None
    # 'log' gains order the moves as 'jaccard' gains do, but are not the same numbers
    _, lg = row_gains(sim, {}, None, target, plant, dataclasses.replace(cfg, row_gain='log'))
    _, jg = row_gains(sim, {}, None, target, plant, cfg)
    assert int(np.argmax(lg)) == int(np.argmax(jg)) and not np.allclose(lg, jg)
    with pytest.raises(ValueError):
        row_gains(sim, {}, None, target, plant, dataclasses.replace(cfg, row_gain='rows'))


def test_matched_oracle_under_gr_scores_moves_with_the_analysts_own_probabilities(db):
    _, backend, scorer = db
    sim = _sim(db)
    for gain, beta in (('jaccard', 40.0), ('log', 2.0)):
        cfg = GenConfig(**{**GR, 'row_gain': gain, 'row_beta': beta})
        for i, plant in enumerate(scorer.plants[:5]):
            s = sim.run('x', plant, cfg, [i, 13])
            target = {a.field: a for a in plant.atoms}
            state, grouping, direct = {}, None, 0.0
            for step in s.steps[1:]:
                if step.typo:
                    continue
                if step.action_type == 'back':
                    state, grouping = {a.field: a for a in step.filters}, None
                    continue
                acts, gains = row_gains(sim, state, grouping, target, plant, cfg)
                after = {a.field: a for a in step.filters}
                taken = (('group', step.grouping[0]) if step.action_type == 'group' else
                         ('relax', step.field) if step.action_type == 'relax' else ('filter', after[step.field]))
                logits = beta * gains
                direct += logits[acts.index(taken)] - (logits.max() + math.log(np.exp(logits - logits.max()).sum()))
                state, grouping = after, step.grouping[0] if step.action_type == 'group' else None
            ctx = _ctx(backend, s.steps)
            whole, _ = controls._row_log_likelihood(ctx, tuple(plant.atoms), beta, gain, {})
            assert whole == pytest.approx(direct, abs=1e-8), (gain, plant.kind)
            # extending a prefix's likelihood gives the same number as scoring the whole history
            half = len(s.steps) // 2
            steps = {}
            _, resume = controls._row_log_likelihood(_ctx(backend, s.steps[:half + 1]), tuple(plant.atoms), beta,
                                                     gain, steps)
            again, _ = controls._row_log_likelihood(ctx, tuple(plant.atoms), beta, gain, steps, resume)
            assert again == pytest.approx(whole, abs=1e-8)
    # goal_recog_matched takes this branch for GR only, on goal_recog's pool
    s = sim.run('x', scorer.plants[0], GenConfig(**GR), [0, 13])
    res = {}
    ctx = _ctx(backend, s.steps[:3], [], res, oracle_gen={'family': 'GR', 'beta': math.nan, 'row_beta': 60.0,
                                                           'row_gain': 'jaccard'})
    top = METHODS['goal_recog_matched'](ctx, 5)
    assert set(res['_pool']['goals']) == set(recognition._candidate_goals(ctx)) and len(top) == 5
    assert sum(p for _, p in top) <= 1 + 1e-9


def test_runner_with_the_controls_leaves_the_other_points_unchanged(db, tmp_path):
    """A sweep with GR and pool_overlap gives G1 the points of a sweep without them."""
    path, _, _ = db
    common = ['--sf', str(SF), '--seeds', str(SEED), '--per-kind', '2', '--n-null', '1', '--betas', '3.87',
              '--sharing', 'unique', '--max-steps', '10', '--max-sessions', '5', '--workers', '2', '--rankers',
              '--data-root', str(path.parent)]
    methods = ['insight_global', 'insight_generic', 'attention_belief', 'goal_recog', 'goal_recog_matched']
    assert run.main(['--output', str(tmp_path / 'plain'), '--families', 'G1', '--methods'] + methods + common) == 0
    assert run.main(['--output', str(tmp_path / 'ctl'), '--families', 'G1', 'GR', '--row-beta', '60',
                     '--methods'] + methods + ['pool_overlap'] + common) == 0
    plain = pd.read_csv(tmp_path / 'plain' / 'points.csv.gz')
    ctl = pd.read_csv(tmp_path / 'ctl' / 'points.csv.gz')
    assert set(ctl.family) == {'G1', 'GR'} and 'pool_overlap' in set(ctl.method)
    keep = [c for c in plain.columns if c != 'seconds']
    same = ctl[(ctl.family == 'G1') & (ctl.method != 'pool_overlap')][keep].reset_index(drop=True)
    pd.testing.assert_frame_equal(same, plain[keep].reset_index(drop=True))
    # the two rankers saw the same pool at every prefix, in both families
    wide = ctl[ctl.method.isin(['goal_recog', 'pool_overlap', 'goal_recog_matched'])].pivot_table(
        index=['family', 'session', 'observed'], columns='method', values='pool_size')
    assert len(wide) and (wide.goal_recog == wide.pool_overlap).all() and (wide.goal_recog == wide.goal_recog_matched).all()
    recall = ctl[(ctl.kind != 'null') & ctl.method.isin(['goal_recog', 'pool_overlap'])].pivot_table(
        index=['family', 'session', 'observed'], columns='method', values='pool_recall')
    assert (recall.goal_recog == recall.pool_overlap).all()
    # config.json of the plain sweep has no trace of the GR options; the GR sweep records them
    import json
    plain_cfg = json.loads((tmp_path / 'plain' / 'config.json').read_text())
    ctl_cfg = json.loads((tmp_path / 'ctl' / 'config.json').read_text())
    assert 'row_beta' not in plain_cfg and 'row_beta' not in plain_cfg['gen']
    assert ctl_cfg['gen']['row_beta'] == 60.0 and ctl_cfg['gen']['row_gain'] == 'jaccard'
    with pytest.raises(SystemExit):
        run.main(['--output', str(tmp_path / 'bad'), '--families', 'GR', '--methods', 'goal_recog'] + common)
