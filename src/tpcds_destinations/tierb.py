"""Tier B: what proposals cost on a real star schema, and what they buy.

    python -m tpcds_destinations.tierb --db data/tpcds_dest/sf10_seed20_... --output artifacts/<dir>

Sessions are simulated on the pre-joined (bitmap) view of an SF10 database.
At a prefix two steps before arrival, each proposer runs at each budget twice:
on the SQL backend over the planted star schema (`sqlbackend.SQLBackend`,
joins on every scan, its cache cleared before each call), for wall-clock time
and rows read; and on the bitmap backend, for pool recall and the recogniser's
hit@5 (the two backends return identical marginals, so the pools are the same;
tested). One row per (session, proposer, budget).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd

from .backend import open_db
from .methods import Context
from .miners import generic_strength
from .proposal import PROPOSERS
from .recognition import BETA_HAT, _recognise
from .run import HIT, TOP_K, simulate_block
from .sqlbackend import SQLBackend


def measure(db: str, families: list[str], proposers: list[str], budgets: list[int], gamma: float,
            sessions_per_family: int, threads: int, gen: dict) -> pd.DataFrame:
    backend, scorer = open_db(db)
    generic_strength(backend)  # the offline history-free list, cached in the database directory for both backends
    sql = SQLBackend(Path(db), threads=threads)
    seed = json.loads((Path(db) / 'manifest.json').read_text())['seed']
    rows = []
    for fam in families:
        beta = BETA_HAT if fam == 'G1' else float('nan')
        sess = [s for s in simulate_block(db, seed, fam, beta, 'unique', 0, json.dumps(gen))
                if s.plant is not None and s.arrival is not None and s.arrival >= 3][:sessions_per_family]
        for i, s in enumerate(sess):
            L = s.arrival - 2
            history = list(s.steps[:L + 1])
            target = tuple(s.plant.atoms)
            for name in proposers:
                for b in budgets:
                    sql._marginals.clear()
                    sql._marginals[frozenset()] = (sql.n, sql.global_counts)  # the one offline scan
                    t0, r0 = time.perf_counter(), sql.rows_read
                    pool_sql = PROPOSERS[name](Context(sql, history, [], np.random.default_rng([L]), resources={}), b)
                    sql_seconds, sql_rows = time.perf_counter() - t0, sql.rows_read - r0
                    ctx = Context(backend, history, [], np.random.default_rng([L]), resources={})
                    pool = PROPOSERS[name](ctx, b)
                    top = _recognise(ctx, TOP_K, BETA_HAT, tag=f'tb{name}', pool=pool, gamma=gamma)
                    j_pool = np.asarray(scorer.jaccard(pool.goals, target)) if pool.goals else np.zeros(0)
                    j_top = scorer.jaccard([g for g, _ in top], target) if top else []
                    rows.append(dict(db=db, family=fam, session=i, kind=s.plant.kind, proposer=name, budget=b,
                                     scans=pool_sql.scans, sql_seconds=sql_seconds, rows_read=sql_rows,
                                     context_rows=pool_sql.rows, same_pool=pool_sql.goals == pool.goals,
                                     pool_size=len(pool.goals), pool_recall=bool((j_pool >= HIT).any()),
                                     hitk=bool(max(j_top, default=0) >= HIT)))
                    print(fam, i, name, b, f'{sql_seconds:.1f}s', rows[-1]['pool_recall'], rows[-1]['hitk'],
                          flush=True)
    return pd.DataFrame(rows)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--db', required=True)
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--families', nargs='+', default=['G1', 'G4'])
    ap.add_argument('--proposers', nargs='+', default=['P0', 'P1', 'PH'])
    ap.add_argument('--budgets', type=int, nargs='+', default=[4, 8, 16, 32])
    ap.add_argument('--gamma', type=float, default=2.0)
    ap.add_argument('--sessions', type=int, default=8, help='per family')
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--p-back', type=float, default=0.35)
    ap.add_argument('--p-typo', type=float, default=0.04)
    args = ap.parse_args(argv)
    if args.output.exists():
        print(f'{args.output} exists; output directories are never overwritten', file=sys.stderr)
        return 1
    gen = {'p_back': args.p_back, 'p_typo': args.p_typo, 'tau': 10.0, 'max_steps': 40}
    d = measure(args.db, args.families, args.proposers, args.budgets, args.gamma, args.sessions, args.threads, gen)
    args.output.mkdir(parents=True)
    d.to_csv(args.output / 'tierb.csv', index=False)
    (args.output / 'config.json').write_text(json.dumps(vars(args), default=str, indent=1))
    t = d.groupby(['proposer', 'budget'])[['scans', 'sql_seconds', 'rows_read', 'pool_recall', 'hitk',
                                           'same_pool']].mean().round(3)
    (args.output / 'summary.md').write_text('# Tier B: proposal cost on the SF10 star schema\n\n' + t.to_string() + '\n')
    print(t.to_string())
    return 0


if __name__ == '__main__':
    sys.exit(main())
