import json
import math

import numpy as np
import pandas as pd
import pytest

from query_data_predictor.react_ida_gonogo import Atom
from tpcds_destinations import elicit, llm, recognition, run, sequence
from tpcds_destinations.backend import open_db
from tpcds_destinations.data import build
from tpcds_destinations.methods import Context
from tpcds_destinations.plant import PlantConfig
from tpcds_destinations.registry import METHODS, NEEDS_MODELS, ORACLE, SPARSE
from tpcds_destinations.trajectories import GenConfig, Simulator, Step

SF, SEED, CONFIG = 0.01, 999, PlantConfig(per_kind=2)
GEN = {'p_back': 0.1, 'p_typo': 0.05, 'tau': 10.0, 'max_steps': 12}


@pytest.fixture(scope='module')
def db(tmp_path_factory):
    path = build(SF, SEED, CONFIG, tmp_path_factory.mktemp('tpcds'))
    backend, scorer = open_db(str(path))
    return path, backend, scorer


@pytest.fixture(scope='module')
def models(db, tmp_path_factory):
    """Tiny sequence models trained on sessions from the test database."""
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    seqs = {'G1': [], 'G2': []}
    for fam in seqs:
        for i, p in enumerate(scorer.plants * 3):
            s = sim.run('t', p, GenConfig(**{**GEN, 'family': fam, 'beta': 4.0}), [i, 5 if fam == 'G1' else 6])
            seqs[fam].append(sequence.session_tokens(s.steps))
    out = tmp_path_factory.mktemp('models')
    for fam, ss in seqs.items():
        mk = sequence.Markov().fit(ss)
        (out / f'markov_{fam}.json').write_text(json.dumps(mk.to_json()))
        (out / f'vocab_{fam}.json').write_text(json.dumps(mk.vocab))
        import torch
        for kind in ('gru', 'transformer'):
            m = sequence.Neural(kind, mk.vocab).fit(ss, epochs=1)
            torch.save(m.net.state_dict(), out / f'{kind}_{fam}.pt')
    return out


def _ctx(backend, steps, crowd=(), resources=None, oracle_gen=None, L=0):
    return Context(backend, list(steps), list(crowd), np.random.default_rng([L]),
                   oracle_gen=oracle_gen, resources=dict(resources or {}))


def test_every_method_sees_only_the_prefix_and_no_plants(db, models):
    _, backend, scorer = db
    assert not hasattr(backend, 'plants')
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    s = sim.run('x', scorer.plants[0], GenConfig(**{**GEN, 'family': 'G2'}), [3])
    junk = [Step('filter', 'cd_gender', (Atom('cd_gender', 'eq', 'M'),), ())] * 3
    res = {'models_dir': str(models), 'family': 'G2'}
    gen = {'family': 'G2', 'beta': math.nan, 'tau': 10.0}
    for name, fn in METHODS.items():
        if name in SPARSE or (':B' in name and not name.endswith(':B8')):  # one budget per proposer, no gammas
            continue
        for L in range(1, len(s.steps), 3):
            og = gen if name in ORACLE else None
            a = fn(_ctx(backend, s.steps[:L], resources=res, oracle_gen=og, L=L), 5)
            b = fn(_ctx(backend, (s.steps[:L] + junk)[:L], resources=res, oracle_gen=og, L=L), 5)
            assert a == b, (name, L)
            assert all(isinstance(sc, float) for _, sc in a), name


def test_sequence_models_are_deterministic_and_roll_forward(db, models):
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    s = sim.run('x', scorer.plants[1], GenConfig(**{**GEN, 'family': 'G1', 'beta': 4.0}), [9])
    res = {'models_dir': str(models), 'family': 'G1'}
    for name in sorted(NEEDS_MODELS):
        a = METHODS[name](_ctx(backend, s.steps[:3], resources=res), 5)
        b = METHODS[name](_ctx(backend, s.steps[:3], resources=res), 5)
        assert a == b and len(a) > 0, name
        assert all(d != tuple(s.steps[2].filters) for d, _ in a)


def test_matched_goal_recognition_gives_the_true_goal_maximal_likelihood(db):
    """A greedy analyst one step from arrival is equally consistent with every goal that
    extends the visited state by one predicate, so the true goal ties for first."""
    _, backend, scorer = db
    sim = Simulator(backend.atoms, scorer.jaccard, 0)
    nf, vocab = recognition._fields(backend), set(backend.atoms)
    for i, p in enumerate(scorer.plants):
        s = sim.run('g', p, GenConfig(**{**GEN, 'beta': math.inf, 'p_back': 0, 'p_typo': 0}), [i, 1])
        prefix = s.steps[:max(2, s.arrival)]
        true = tuple(sorted(p.atoms, key=lambda a: (a.field, a.op, a.term)))
        ctx = _ctx(backend, prefix, crowd=[true], oracle_gen={'family': 'G1', 'beta': math.inf, 'tau': 10})
        goals = recognition._candidate_goals(ctx)
        assert true in goals
        ll = {g: recognition.log_likelihood(prefix, g, nf, vocab, math.inf) for g in goals}
        assert ll[true] == pytest.approx(max(ll.values())), p.kind
        # A goal the analyst moved away from is ruled out.
        wrong = tuple(a for a in true if a not in prefix[1].filters) + (Atom('cd_gender', 'eq', 'F'),)
        assert recognition.log_likelihood(prefix, wrong, nf, vocab, math.inf) < ll[true]


def test_validity_credits_plants_and_rejects_single_predicates(db):
    _, backend, scorer = db
    for p in scorer.plants:
        assert scorer.valid(p.atoms), p.kind
        assert not scorer.valid(p.atoms[:1])


def test_posthoc_elicitation_matches_the_simulation_without_anchoring(db):
    path, backend, scorer = db
    opts = dict(db_dirs={str(SEED): str(path)}, n_null=1, gen=GEN, methods=['insight_context'], rankers=[],
                ranker_families=[])
    method = 'insight_context'
    for idx in range(4):
        spec = (SEED, 'G1', 4.0, 'unique', idx)
        recs = pd.DataFrame(run.run_session(spec, opts))
        recs = recs[(recs.method == method) & (recs.observed >= 1)]
        if recs.empty or not recs.arrived.iloc[0]:
            continue
        thr = float(recs.score1.median())
        shown = recs[recs.score1 >= thr]
        acc = shown[shown.hitk]
        expect_early = len(acc) > 0
        got = elicit.run_one(spec + (method, 0.5, 0.0, thr), opts)[0]
        assert got['ended_early'] == expect_early
        if expect_early:
            assert got['steps_saved'] == recs.arrival.iloc[0] - acc.observed.iloc[0]


def test_llm_parser_and_stubbed_caller(db, tmp_path):
    _, backend, scorer = db
    reply = ('Here: [{"filters": [{"field": "cd_gender", "op": "eq", "term": "F"}], "confidence": 0.7}, '
             '{"filters": [{"field": "bogus", "op": "eq", "term": "x"}]}, {"filters": "no"}, '
             '{"filters": [{"field": "d_year", "op": "ge", "term": "2000"}]}]')
    out = llm.parse(reply, set(backend.cat + backend.num))
    assert out == [((Atom('cd_gender', 'eq', 'F'),), 0.7)]
    assert llm.parse('no json at all', set(backend.cat)) == []
    caller = llm.Caller("echo '[{\"filters\": [{\"field\": \"cd_gender\", \"op\": \"eq\", \"term\": \"M\"}], "
                        "\"confidence\": 0.4}]'", tmp_path / 'cache')
    steps = [Step('start', None, (), ())]
    got = llm.m_llm_log(_ctx(backend, steps, resources={'llm': caller}), 5)
    assert got == [((Atom('cd_gender', 'eq', 'M'),), 0.4)]
    assert caller.calls == 1
    llm.m_llm_log(_ctx(backend, steps, resources={'llm': caller}), 5)
    assert caller.calls == 1  # cached


def test_runner_reports_new_metrics(db, models, tmp_path):
    path, _, _ = db
    out = tmp_path / 'out'
    argv = ['--output', str(out), '--sf', str(SF), '--seeds', str(SEED), '--per-kind', '2', '--n-null', '1',
            '--betas', '4', '--families', 'G1', '--sharing', 'unique', '--max-steps', '10',
            '--max-sessions', '4', '--workers', '2', '--rankers',
            '--methods', 'current', 'insight_global', 'insight_context', 'aide_tree', 'dsm_box', 'goal_recog',
            'gru', '--models-dir', str(models), '--data-root', str(path.parent)]
    assert run.main(argv) == 0
    points = pd.read_csv(out / 'points.csv.gz')
    assert {'score1', 'n_valid', 'n_target', 'role'} <= set(points.columns)
    for name in ('risk_coverage.csv', 'candidate_classes.csv', 'elicitation.csv', 'summary.md'):
        assert (out / name).exists(), name
