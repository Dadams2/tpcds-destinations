import dataclasses

from tpcds_destinations.policies import Env
from tpcds_destinations.trajectories import GenConfig, Simulator

from test_baselines import GEN, db  # noqa: F401  (module-scoped fixture)


def _sim(db):
    _, backend, scorer = db
    return Simulator(backend.atoms, scorer.jaccard, 0, env=Env(backend))


def test_new_families_are_deterministic_and_reach_some_destinations(db):
    _, _, scorer = db
    for fam in ('G3', 'G4'):
        cfg = GenConfig(**{**GEN, 'family': fam, 'max_steps': 30})
        runs = [[_sim(db).run('x', p, cfg, [i, 9]) for i, p in enumerate(scorer.plants)] for _ in range(2)]
        assert [[s.steps for s in r] for r in runs[0:1]] == [[s.steps for s in r] for r in runs[1:2]]
        assert any(s.arrival is not None for s in runs[0]), fam
        null = _sim(db).run('n', None, cfg, [1, 9])
        assert null.arrival is None and len(null.steps) == cfg.max_steps + 1


def test_insight_follower_never_reads_the_pattern_values(db):
    """Two plants that differ only in their pattern's values give the same moves until one arrives."""
    _, backend, scorer = db
    cfg = GenConfig(**{**GEN, 'family': 'G3', 'max_steps': 20})
    for i, p in enumerate(scorer.plants):
        other = []
        for a in p.pattern:
            alts = [b for b in backend.atoms if b.field == a.field and b != a]
            other.append(alts[0] if alts else a)
        q = dataclasses.replace(p, pattern=other)
        a = _sim(db).run('x', p, cfg, [i, 3])
        b = _sim(db).run('x', q, cfg, [i, 3])
        n = min(len(a.steps), len(b.steps))
        assert a.steps[:n] == b.steps[:n], p.kind


def test_tuner_jumper_takes_multi_predicate_steps(db):
    _, _, scorer = db
    cfg = GenConfig(**{**GEN, 'family': 'G4', 'p_back': 0, 'p_typo': 0, 'max_steps': 30})
    jumps = 0
    for i, p in enumerate(scorer.plants):
        s = _sim(db).run('x', p, cfg, [i, 5])
        for a, b in zip(s.steps, s.steps[1:]):
            jumps += len(set(b.filters) - set(a.filters)) >= 2
    assert jumps > 0
