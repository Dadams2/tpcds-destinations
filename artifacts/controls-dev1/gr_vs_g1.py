"""How far is the GR analyst from the recogniser's model? Dev diagnostic, sessions only.

Re-simulates the sweep's sessions (same seeds as run.py, so the same sessions) for G1 at beta-hat
and GR, and reports per family, over sessions with a destination:

- the mix of step types (filter, relax, group, back, mistyped);
- the mean log-probability per scored move that the recogniser's own model (Boltzmann on the
  predicate mismatch, beta-hat 3.87) gives the analyst's moves under the true destination, and the
  same under the GR rule (the matched oracle's likelihood). A model that describes the analyst gives
  its moves a higher log-probability;
- how often a filter move adds a predicate of the destination, and how often the first destination
  predicate added is the one whose rows overlap the destination most (GR's preference).

    python artifacts/controls-dev1/gr_vs_g1.py --seeds 0 1 2 3 4 5 6 7 8 9 --row-beta 400 \
        --output artifacts/controls-dev1/analysis/gr_vs_g1.csv
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import math
import multiprocessing
from pathlib import Path
import sys

import numpy as np
import pandas as pd

GEN = {'p_back': 0.35, 'p_typo': 0.04, 'tau': 10.0, 'max_steps': 40}


def one_seed(args):
    seed, data_root, row_beta, row_gain = args
    from tpcds_destinations import controls, recognition
    from tpcds_destinations.backend import open_db
    from tpcds_destinations.data import cache_dir
    from tpcds_destinations.methods import Context
    from tpcds_destinations.plant import PlantConfig
    from tpcds_destinations.run import simulate_block
    d = cache_dir(1.0, seed, PlantConfig.for_view('narrow'), Path(data_root))
    backend, scorer = open_db(str(d))
    nf, vocab = recognition._fields(backend), set(backend.atoms)
    rows = []
    for family, beta in (('G1', 3.87), ('GR', math.nan)):
        gen = dict(GEN, **({'row_beta': row_beta, 'row_gain': row_gain} if family == 'GR' else {}))
        sessions = simulate_block(str(d), seed, family, beta, 'unique', 4, json.dumps(gen))
        for i, s in enumerate(sessions):
            if s.plant is None:
                continue
            target = tuple(s.plant.atoms)
            tset = set(target)
            steps = s.steps[1:]
            kinds = ['typo' if x.typo else x.action_type for x in steps]
            scored = sum(k in ('filter', 'relax', 'group') for k in kinds)
            ll_g1 = recognition.log_likelihood(s.steps, target, nf, vocab, 3.87)
            ctx = Context(backend, list(s.steps), [], np.random.default_rng(0))
            ll_gr, _ = controls._row_log_likelihood(ctx, target, row_beta, row_gain, {})
            adds, first_best = [], math.nan
            single = dict(zip(target, scorer.jaccard([(a,) for a in target], target)))
            prev = set()
            for x in steps:
                cur = set(x.filters)
                if not x.typo and x.action_type == 'filter':
                    new = cur - prev
                    adds.append(bool(new & tset))
                    if math.isnan(first_best) and not prev and new & tset:
                        first_best = float(max(single, key=single.get) in new)
                if not x.typo:
                    prev = cur
            rows.append(dict(seed=seed, family=family, session=i, arrived=s.arrival is not None, n_steps=len(steps),
                             scored=scored, ll_g1_model=ll_g1, ll_gr_model=ll_gr,
                             **{k: kinds.count(k) for k in ('filter', 'relax', 'group', 'back', 'typo')},
                             filter_adds_target=float(np.mean(adds)) if adds else math.nan,
                             first_from_empty_is_most_overlapping=first_best))
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--data-root', type=Path, default=Path('data/tpcds_dest'))
    ap.add_argument('--row-beta', type=float, required=True)
    ap.add_argument('--row-gain', default='jaccard')
    ap.add_argument('--workers', type=int, default=10)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args(argv)
    if any(s >= 100 for s in args.seeds):
        print('dev seeds only', file=sys.stderr)
        return 1
    if args.output.exists():
        print(f'{args.output} exists; never overwritten', file=sys.stderr)
        return 1
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context('spawn')) as pool:
        rows = [r for part in pool.map(one_seed, [(s, str(args.data_root), args.row_beta, args.row_gain)
                                                  for s in args.seeds]) for r in part]
    df = pd.DataFrame(rows)
    df.to_csv(args.output, index=False)
    out = []
    for fam, g in df.groupby('family'):
        tot = g[['filter', 'relax', 'group', 'back', 'typo']].sum()
        out.append(dict(family=fam, sessions=len(g), **{f'share_{k}': tot[k] / tot.sum() for k in tot.index},
                        logp_per_move_g1_model=g.ll_g1_model.sum() / g.scored.sum(),
                        logp_per_move_gr_model=g.ll_gr_model.sum() / g.scored.sum(),
                        filter_adds_target=g.filter_adds_target.mean(),
                        first_from_empty_is_most_overlapping=g.first_from_empty_is_most_overlapping.mean()))
    table = pd.DataFrame(out)
    table.to_csv(args.output.with_name(args.output.stem + '_table.csv'), index=False)
    print(table.round(3).T.to_string())
    return 0


if __name__ == '__main__':
    sys.exit(main())
