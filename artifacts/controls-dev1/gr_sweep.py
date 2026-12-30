"""Temperature sweep for the GR analyst (policies.row_overlap): sessions only, no method is run.

For each dev seed and each whole plant it simulates G1 at beta-hat 3.87 and GR at a grid of
`row_beta` for both gain definitions, with the goal-directed experiment's noise (back 0.35, typo
0.04, cap 40), and reports per setting: arrival rate, the share of sessions the slice keeps
(arrive, one or more actions observed, two or more steps before arrival: arrival step >= 3), the
share of filter and relax moves that reduce the predicate mismatch (`run._improving_share`), and
the arrival step. GR's temperature is chosen from this table alone, before any method is scored.

    python artifacts/controls-dev1/gr_sweep.py --seeds 0 1 2 3 4 5 6 7 8 9 --workers 10 \
        --output artifacts/controls-dev1/gr_sweep

Seeds 100+ are refused: this is a dev script.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

import numpy as np
import pandas as pd

GRID = {'jaccard': [20, 50, 100, 200, 400, 1000], 'log': [1, 2, 3, 4, 6]}
GEN = {'p_back': 0.35, 'p_typo': 0.04, 'tau': 10.0, 'max_steps': 40}


def _first_moves(sess, target, k=2):
    """Share of the first k filter or relax moves that reduce the mismatch, and of the later ones."""
    def dist(filters):
        s = {a.field: a for a in filters}
        return sum(1 for f, t in target.items() if s.get(f) != t) + sum(1 for f, a in s.items() if target.get(f) != a)
    moves = [dist(b.filters) < dist(a.filters) for a, b in zip(sess.steps, sess.steps[1:])
             if not b.typo and b.action_type in ('filter', 'relax')]
    early, late = moves[:k], moves[k:]
    return (float(np.mean(early)) if early else math.nan, float(np.mean(late)) if late else math.nan)


def one_seed(args):
    seed, data_root, grid = args
    from tpcds_destinations.backend import open_db
    from tpcds_destinations.data import cache_dir
    from tpcds_destinations.plant import PlantConfig
    from tpcds_destinations.policies import Env
    from tpcds_destinations.run import _code, _improving_share
    from tpcds_destinations.trajectories import GenConfig, Simulator
    d = cache_dir(1.0, seed, PlantConfig.for_view('narrow'), Path(data_root))
    assert (d / 'manifest.json').exists(), d
    backend, scorer = open_db(str(d))
    sim = Simulator(backend.atoms, scorer.jaccard, seed, env=Env(backend))
    settings = [('G1', 3.87, 'G1', 3.87)] + [('GR', math.nan, gain, b) for gain, bs in grid.items() for b in bs]
    rows = []
    for family, beta, gain, value in settings:
        cfg = GenConfig(**GEN, family=family, beta=beta, **({} if family == 'G1' else
                                                             {'row_gain': gain, 'row_beta': float(value)}))
        for i, plant in enumerate(scorer.plants):
            s = sim.run(f'{i:02d}', plant, cfg, [seed, _code(family), _code(beta), _code('unique'), i])
            early, late = _first_moves(s, {a.field: a for a in plant.atoms})
            rows.append(dict(seed=seed, family=family, gain=gain, value=value, session=i, kind=plant.kind,
                             n_atoms=len(plant.atoms), arrived=s.arrival is not None,
                             arrival=s.arrival if s.arrival is not None else -1, n_steps=len(s.steps) - 1,
                             eligible=s.arrival is not None and s.arrival >= 3,
                             improving=_improving_share(s), improving_first2=early, improving_later=late))
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--data-root', type=Path, default=Path('data/tpcds_dest'))
    ap.add_argument('--workers', type=int, default=10)
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--jaccard', type=float, nargs='*', default=GRID['jaccard'])
    ap.add_argument('--log', type=float, nargs='*', default=GRID['log'])
    args = ap.parse_args(argv)
    if any(s >= 100 for s in args.seeds):
        print('dev seeds only', file=sys.stderr)
        return 1
    if args.output.exists():
        print(f'{args.output} exists; never overwritten', file=sys.stderr)
        return 1
    grid = {'jaccard': args.jaccard, 'log': args.log}
    import multiprocessing
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context('spawn')) as pool:
        rows = [r for part in pool.map(one_seed, [(s, str(args.data_root), grid) for s in args.seeds]) for r in part]
    args.output.mkdir(parents=True)
    df = pd.DataFrame(rows)
    df.to_csv(args.output / 'sessions.csv', index=False)
    arrived = df[df.arrived]
    table = df.groupby(['family', 'gain', 'value'], sort=False).agg(
        sessions=('arrived', 'size'), arrival_rate=('arrived', 'mean'), eligible=('eligible', 'sum'),
        improving=('improving', 'mean'), improving_first2=('improving_first2', 'mean'),
        improving_later=('improving_later', 'mean'), steps=('n_steps', 'mean'))
    table['arrival_step'] = arrived.groupby(['family', 'gain', 'value'], sort=False).arrival.mean()
    table['improving_eligible'] = df[df.eligible].groupby(['family', 'gain', 'value'], sort=False).improving.mean()
    table.round(3).to_csv(args.output / 'table.csv')
    print(table.round(3).to_string())
    return 0


if __name__ == '__main__':
    sys.exit(main())
