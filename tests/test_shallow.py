import json

import numpy as np
import pytest

from tpcds_destinations.backend import open_db
from tpcds_destinations.process_sim import load_depths, start_and_target
from tpcds_destinations.shallow import ShallowConfig, build_shallow, plant_validity


@pytest.fixture(scope='module')
def shallow_db(tmp_path_factory):
    path = build_shallow(0.01, 999, ShallowConfig(per_kind=2), tmp_path_factory.mktemp('shallow'))
    backend, scorer = open_db(str(path))
    return path, backend, scorer


def test_shallow_plants_are_two_significant_predicates(shallow_db):
    path, _, scorer = shallow_db
    assert len(scorer.plants) == 6
    for p in scorer.plants:
        assert len(p.context) == 1 and len(p.pattern) == 1
        assert p.kind in ('structural', 'distributional', 'join_only')
    v = plant_validity(path)
    assert all(x['valid'] and x['rank'] == 1 for x in v.values())


def test_arms_start_where_they_should(shallow_db):
    _, _, scorer = shallow_db
    plants = scorer.plants
    rng = np.random.default_rng(0)
    start, target = start_and_target(plants, 1, rng, 'shallow-1', None, True)
    assert target is plants[1] and start == tuple(plants[1].context)
    start, target = start_and_target(plants, 1, rng, 'shallow-1', None, False)
    assert target is None and len(start) == 1 and start[0] in [p.context[0] for p in plants]
    for arm in ('shallow-2', 'whole'):
        start, target = start_and_target(plants, 2, rng, arm, None, True)
        assert start == () and target is plants[2]
    insides = [len(start_and_target(plants, 0, rng, 'shallow', [0.8, 0.2], d)[0]) for d in [True, False] * 200]
    assert 0.7 < np.mean(insides) < 0.9


def test_legacy_targets_are_cut_plants(shallow_db):
    _, _, scorer = shallow_db
    rng = np.random.default_rng(0)
    start, target = start_and_target(scorer.plants, 0, rng, None, [1.0], True)
    assert start == () and len(target.atoms) == 1
    assert start_and_target(scorer.plants, 0, rng, None, None, True)[1] is scorer.plants[0]
    assert start_and_target(scorer.plants, 0, rng, None, None, False) == ((), None)


def test_depth_file_formats(tmp_path):
    for body in ([1, 3], {'react_ida': [1, 3]}, {'react_ida': {'depth_distribution': [1, 3]}}):
        f = tmp_path / 'd.json'
        f.write_text(json.dumps(body))
        assert load_depths(f, 'react_ida') == [0.25, 0.75]
