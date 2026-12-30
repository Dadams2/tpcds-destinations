"""A learned reranker for large candidate pools.

The posterior (likelihood x data-evidence prior) ranks a wide pool poorly: lattice
neighbours that each miss one predicate the analyst has not touched tie with the
destination. This module learns a scoring function over features the system
already has for free, without extra scans:

- the candidate's log-likelihood, data evidence and posterior, relative to the pool's best,
  and its posterior rank;
- how it relates to the trajectory: predicates shared with the current state, dropped from
  it, never visited, visited at some point; attention on the attributes it adds;
  numeric predicates it adds;
- the session's length, the pool's size, and which proposer source produced it.

It deliberately leaves out the candidate's absolute size and join depth. Those describe the
benchmark's planter (destinations have three or four predicates; deep attributes appear
only in planted patterns), not the analyst.

    python -m tpcds_destinations.rerank features --view A --seeds 10 ... --families G1 G2 --out f.parquet
    python -m tpcds_destinations.rerank train --features f.parquet --out artifacts/rerank-v1

The method `recog@<proposer>:B<n>:g2:L` scores the pool with the model saved at
$TPCDS_RERANK_MODEL (default artifacts/rerank-v1/model.pkl).
"""
from __future__ import annotations

import argparse
import json
import math
import os
from pathlib import Path
import pickle
import sys

import numpy as np
import pandas as pd

from .methods import Context, Description, Scored, _attended, _clean
from .schema import BY_NAME

SOURCES = ['frontier', 'generic', 'crowd', 'state', 'state2', 'search', 'core', 'sweep', 'tried', 'core2',
           'neighbour', 'neighbour2']
FEATURES = ['ll', 'logq', 'post', 'rank', 'n_cur', 'n_drop', 'n_new', 'n_visited', 'att_new', 'numeric_new',
            'steps', 'pool'] + [f'src_{s}' for s in SOURCES]
DEFAULT_MODEL = Path('artifacts/rerank-v1/model.pkl')
_MODELS: dict[str, object] = {}


def features(history, goals: list[Description], sources: list[str], ll: np.ndarray, quality, gamma: float = 2.0
             ) -> pd.DataFrame:
    q = np.log(np.asarray(quality, dtype=float))
    post = ll + gamma * q
    rank = np.argsort(np.argsort(-post, kind='stable'), kind='stable')
    cur = set(_clean(history[-1].filters)) if history else set()
    visited = {a for st in history for a in _clean(st.filters)}
    att = _attended(history, decay=0.8, window=None)
    rows = []
    for i, g in enumerate(goals):
        gs = set(g)
        new = [a for a in g if a not in visited]
        row = dict(ll=ll[i] - ll.max(), logq=q[i], post=post[i] - post.max(), rank=rank[i],
                   n_cur=len(gs & cur), n_drop=len(cur - gs), n_new=len(new), n_visited=len(gs & visited),
                   att_new=sum(att.get(a.field, 0.0) for a in new),
                   numeric_new=sum(BY_NAME[a.field].numeric for a in new), steps=len(history), pool=len(goals))
        for s in SOURCES:
            row[f'src_{s}'] = int(sources[i] == s)
        rows.append(row)
    return pd.DataFrame(rows, columns=FEATURES)


def load_model(path: Path | None = None):
    path = Path(path or os.environ.get('TPCDS_RERANK_MODEL', DEFAULT_MODEL))
    key = str(path.resolve())
    if key not in _MODELS:
        with open(path, 'rb') as fh:
            _MODELS[key] = pickle.load(fh)
    return _MODELS[key]


def rerank(ctx: Context, pool, k: int, gamma: float, tag: str) -> list[Scored]:
    """Score a pool with the learned model; leave the full ranking for the runner."""
    from .recognition import BETA_HAT, loglik
    if not pool.goals:
        ctx.resources['_pool'] = dict(goals=[], scans=pool.scans, rows=pool.rows)
        return []
    ll = loglik(ctx, pool.goals, BETA_HAT, tag=tag)
    X = features(ctx.history, pool.goals, pool.sources, ll, pool.quality, gamma)
    model = load_model()
    p = model.predict_proba(X[model.feature_names_in_])[:, 1]
    order = np.argsort(-p, kind='stable')
    ranked = [(pool.goals[i], float(p[i])) for i in order]
    ctx.resources['_pool'] = dict(goals=[g for g, _ in ranked], scans=pool.scans, rows=pool.rows)
    return ranked[:k]


def rerank_method(proposer: str, budget: int | None, gamma: float = 2.0):
    from .proposal import PROPOSERS
    make = PROPOSERS[proposer]

    def m(ctx: Context, k: int) -> list[Scored]:
        return rerank(ctx, make(ctx, budget), k, gamma, tag=f'hat@{proposer}')
    return m


# ------------------------------------------------------------------ offline: features and training

def _session_rows(spec) -> list[dict]:
    from .backend import open_db
    from .proposal import PROPOSERS
    from .recognition import BETA_HAT, loglik
    from .run import simulate_block
    db, seed, fam, proposer, budget, gen = spec
    b, scorer = open_db(db)
    out = []
    block = simulate_block(db, seed, fam, BETA_HAT if fam == 'G1' else math.nan, 'unique', 4, json.dumps(gen))
    for idx, s in enumerate(block):
        if s.plant is None or s.arrival is None:
            continue
        target = tuple(s.plant.atoms)
        res: dict = {}
        crowd = [o.endpoint for j, o in enumerate(block) if j != idx]  # as run_session gives every method
        for L in range(1, s.arrival - 1):  # prefixes at least two steps before arrival
            hist = list(s.steps[:L + 1])
            ctx = Context(b, hist, crowd, np.random.default_rng([L]), resources=res)
            pool = PROPOSERS[proposer](ctx, budget)
            if not pool.goals:
                continue
            ll = loglik(ctx, pool.goals, BETA_HAT, tag=f'f{proposer}')
            X = features(hist, pool.goals, pool.sources, ll, pool.quality)
            X['label'] = (np.asarray(scorer.jaccard(pool.goals, target)) >= 0.5).astype(int)
            X['seed'], X['family'], X['session'], X['L'] = seed, fam, s.session_id, L
            out += X.to_dict('records')
            res = ctx.resources
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    f = sub.add_parser('features')
    f.add_argument('--db-dirs', nargs='+', required=True, help='seed=dir pairs')
    f.add_argument('--families', nargs='+', default=['G1', 'G2'])
    f.add_argument('--proposer', default='P1')
    f.add_argument('--budget', type=int, default=32)
    f.add_argument('--workers', type=int, default=8)
    f.add_argument('--out', type=Path, required=True)
    t = sub.add_parser('train')
    t.add_argument('--features', type=Path, nargs='+', required=True)
    t.add_argument('--out', type=Path, required=True)
    args = ap.parse_args(argv)
    if args.cmd == 'features':
        from multiprocessing import get_context
        gen = {'p_back': 0.35, 'p_typo': 0.04, 'tau': 10.0, 'max_steps': 40}
        specs = []
        for pair in args.db_dirs:
            seed, db = pair.split('=', 1)
            specs += [(db, int(seed), fam, args.proposer, args.budget, gen) for fam in args.families]
        rows = []
        with get_context('spawn').Pool(args.workers) as p:
            for r in p.imap_unordered(_session_rows, specs):
                rows += r
        pd.DataFrame(rows).to_parquet(args.out)
        print(len(rows), 'rows')
        return 0
    from sklearn.ensemble import HistGradientBoostingClassifier
    d = pd.concat([pd.read_parquet(p) for p in args.features], ignore_index=True)
    model = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.05, max_leaf_nodes=31, random_state=0,
                                           class_weight='balanced')
    model.fit(d[FEATURES], d.label)
    if args.out.exists():
        print(f'{args.out} exists; output directories are never overwritten', file=sys.stderr)
        return 1
    args.out.mkdir(parents=True)
    with open(args.out / 'model.pkl', 'wb') as fh:
        pickle.dump(model, fh)
    (args.out / 'config.json').write_text(json.dumps(dict(
        features=FEATURES, rows=len(d), positives=int(d.label.sum()), families=sorted(d.family.unique()),
        seeds=sorted(int(s) for s in d.seed.unique()), sources=[str(p) for p in args.features]), indent=1))
    print('trained on', len(d), 'rows,', int(d.label.sum()), 'positives')
    return 0


if __name__ == '__main__':
    sys.exit(main())
