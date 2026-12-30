"""Simulated sessions of every length, for calibrating the directed-session test
(`query_data_predictor.directedness`).

The test compares how a session approached its own last filtered state with
how the benchmark's random walks of the same length approach theirs. The
baseline sessions in `process_sim` all run to 40 steps or to arrival, so this
module draws each session's step budget uniformly from [min, max] instead.
Families: `null` (uniform over the same moves as G1, with its back and typo
rates), `G1` and `G2`, with the reported generator settings.

    python -m tpcds_destinations.directed_calib --output artifacts/<dir> \\
        --seeds 0 1 2 3 4 5 6 7 8 9 --per-seed 2000 --families null G1 G2

Dev seeds only. Result sizes are not computed (the test does not use them).
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import dataclasses
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from query_data_predictor.exploration_logs import RawSession, RawStep, State, annotate
from .backend import open_db
from .data import build
from .plant import PlantConfig
from .process_sim import BASELINE_GEN, TABLE
from .trajectories import GenConfig, Simulator


def _raw(sess, dataset: str) -> RawSession:
    raw = RawSession(dataset, sess.session_id, sess.session_id)
    for st in sess.steps:
        raw.steps.append(RawStep(State(TABLE, frozenset(st.filters), tuple(st.grouping), rows=float('nan'))))
    return raw


def _block(job) -> list[RawSession]:
    db_dir, seed, family, n, lo, hi = job
    backend, scorer = open_db(db_dir)
    plants = scorer.plants
    sim = Simulator(backend.atoms, scorer.jaccard, seed)
    base = GenConfig(**{**BASELINE_GEN, 'family': 'G1' if family == 'null' else family})
    rng = np.random.default_rng([seed, sum(map(ord, family)), 23])
    out = []
    for i in range(n):
        gen = dataclasses.replace(base, max_steps=int(rng.integers(lo, hi + 1)))
        plant = None if family == 'null' else plants[i % len(plants)]
        s = sim.run(f'{seed}-{family}-{i:05d}', plant, gen, [seed, sum(map(ord, family)), 23, i])
        out.append(_raw(s, f'sim_{family}'))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--seeds', type=int, nargs='+', default=list(range(10)))
    ap.add_argument('--families', nargs='+', default=['null', 'G1', 'G2'])
    ap.add_argument('--per-seed', type=int, default=2000, help='sessions per seed and family')
    ap.add_argument('--min-steps', type=int, default=2)
    ap.add_argument('--max-steps', type=int, default=60)
    ap.add_argument('--sf', type=float, default=1.0)
    ap.add_argument('--data-root', type=Path, default=Path('data/tpcds_dest'))
    ap.add_argument('--workers', type=int, default=32)
    args = ap.parse_args(argv)
    if any(s >= 100 for s in args.seeds):
        print('dev seeds only (0-99)', file=sys.stderr)
        return 1
    if args.output.exists():
        print(f'{args.output} exists; refusing to overwrite', file=sys.stderr)
        return 1
    dirs = {s: str(build(args.sf, s, PlantConfig.for_view('narrow'), args.data_root)) for s in args.seeds}
    jobs = [(dirs[s], s, f, args.per_seed, args.min_steps, args.max_steps) for s in args.seeds for f in args.families]
    with ProcessPoolExecutor(min(args.workers, len(jobs))) as ex:
        sessions = [r for block in ex.map(_block, jobs) for r in block]
    steps = annotate(sessions)
    args.output.mkdir(parents=True)
    steps.to_parquet(args.output / 'steps.parquet', index=False)
    print(steps.groupby('dataset').session.nunique().to_string())
    return 0


if __name__ == '__main__':
    sys.exit(main())
