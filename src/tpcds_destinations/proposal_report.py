"""Proposals under a budget: quality-cost tables from a run's points.

    python -m tpcds_destinations.proposal_report artifacts/<run> [--include artifacts/<other run> ...]

For non-null sessions that arrived, >= 2 steps before arrival (observed >= 1):
pool recall (the destination is among the candidates the recogniser scored),
hit@5, the destination's rank when proposed, pool size, scans and seconds per
call, by generator family and method; pool recall by plant kind; and selective
hit@5 with the null false-destination rate at 50% coverage. Paired comparisons
(clustered bootstrap over sessions) are printed for `--compare A B` pairs.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from .run import risk_coverage


def load(runs: list[Path]) -> pd.DataFrame:
    frames = []
    for r in runs:
        f = r / 'points.csv.gz' if (r / 'points.csv.gz').exists() else r
        frames.append(pd.read_csv(f, low_memory=False))
    p = pd.concat(frames, ignore_index=True)
    p = p.assign(kind=p.kind.fillna('null'))
    for c in ('hitk', 'pool_recall', 'arrived'):
        if c in p:
            p[c] = p[c].replace({'True': 1.0, 'False': 0.0}).astype(float)
    p['arrived'] = p.arrived.astype(bool)
    if 'group' not in p:
        p['group'] = 'search'
    return p


def early(p: pd.DataFrame) -> pd.DataFrame:
    return p[(p.group == 'search') & (p.kind != 'null') & p.arrived & (p.steps_before >= 2) & (p.observed >= 1)]


def per_session(q: pd.DataFrame, col: str) -> pd.DataFrame:
    return q.groupby(['family', 'seed', 'sharing', 'session', 'method'])[col].mean().unstack('method')


def compare(q: pd.DataFrame, a: str, b: str, col: str, reps: int = 2000, seed: int = 0) -> dict:
    """Mean paired difference a - b over sessions, with a session-cluster bootstrap 95% interval."""
    per = per_session(q, col)
    if a not in per or b not in per:
        return {}
    d = (per[a] - per[b]).dropna().to_numpy()
    if not len(d):
        return {}
    rng = np.random.default_rng(seed)
    boots = [d[rng.integers(len(d), size=len(d))].mean() for _ in range(reps)]
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return dict(a=a, b=b, metric=col, diff=float(d.mean()), lo=float(lo), hi=float(hi), sessions=len(d))


def tables(p: pd.DataFrame) -> list[str]:
    q = early(p)
    out = []
    cols = [c for c in ('pool_recall', 'hitk', 'pool_rank', 'pool_size', 'scans', 'seconds') if c in q]
    t = q.assign(pool_rank=q.pool_rank.where(q.pool_rank >= 0)) if 'pool_rank' in q else q
    out += ['## Quality and cost, >= 2 steps before arrival', '',
            t.groupby(['family', 'method'])[cols].mean().round(3).to_string(), '']
    if 'pool_recall' in q:
        out += ['## Pool recall by plant kind', '',
                q.groupby(['family', 'kind', 'method']).pool_recall.mean().unstack('method').round(2).to_string(), '']
    rc = risk_coverage(p)
    if not rc.empty:
        out += ['## Selective hit@5 and null false-destination rate', '',
                rc[[c for c in rc.columns if '50%' in c or c == 'n']].round(3).to_string(), '']
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run', type=Path)
    ap.add_argument('--include', type=Path, nargs='*', default=[])
    ap.add_argument('--compare', nargs=2, action='append', default=[], metavar=('A', 'B'))
    ap.add_argument('--family', nargs='*', help='restrict to these generator families')
    args = ap.parse_args(argv)
    pd.set_option('display.width', 250)
    pd.set_option('display.max_columns', 50)
    p = load([args.run] + args.include)
    if args.family:
        p = p[p.family.isin(args.family)]
    print('\n'.join(tables(p)))
    q = early(p)
    for a, b in args.compare:
        for col in ('pool_recall', 'hitk'):
            r = compare(q, a, b, col)
            if r:
                print(f"{a} - {b} on {col}: {r['diff']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] (n={r['sessions']})")
    return 0


if __name__ == '__main__':
    sys.exit(main())
