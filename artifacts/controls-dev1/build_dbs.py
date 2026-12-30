"""Build and mine whole-plant databases one at a time, before any parallel sweep starts.

One process, one seed after another: `data.build` (dsdgen, planting, facts.parquet; default plant
strength, the `narrow` view, 24 plants of three or four predicates), then the two mining caches the
sweep reads (`global_insights`, `generic_insights`). A sweep that starts afterwards only reads
these files.

    python artifacts/controls-dev1/build_dbs.py --seeds 0 1 2 3 4 5 6 7 8 9

Seeds 100+ are held-out: they need --prereg naming a pre-registration with a `**Frozen` line.
"""
import argparse
import json
from pathlib import Path
import sys
import time

from tpcds_destinations.backend import open_db
from tpcds_destinations.data import build
from tpcds_destinations.methods import global_insights
from tpcds_destinations.miners import generic_insights
from tpcds_destinations.plant import PlantConfig


def frozen(path) -> bool:
    return path is not None and path.is_file() and any(
        line.startswith('**Frozen') for line in path.read_text().splitlines())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--sf', type=float, default=1.0)
    ap.add_argument('--data-root', type=Path, default=Path('data/tpcds_dest'))
    ap.add_argument('--prereg', type=Path, help='the frozen pre-registration a held-out run (seeds 100+) follows')
    args = ap.parse_args(argv)
    if any(s >= 100 for s in args.seeds) and not frozen(args.prereg):
        print('seeds 100+ need --prereg FILE, a pre-registration with a **Frozen line', file=sys.stderr)
        return 1
    for seed in args.seeds:
        t = time.time()
        d = build(args.sf, seed, PlantConfig.for_view('narrow'), args.data_root)
        backend, scorer = open_db(str(d))
        global_insights(backend)
        generic_insights(backend)
        ranks = json.loads((d / 'manifest.json').read_text())['final_oracle_ranks']
        left = sorted(p.name for p in d.glob('*.tmp'))
        files = [f for f in ('facts.parquet', 'manifest.json', 'global_insights_wracc.json', 'insight_generic.json')
                 if not (d / f).is_file() or (d / f).stat().st_size == 0]
        print(f'{d} valid {len(scorer.plants)} plants, rank1 {sum(r == 1 for r in ranks)}/{len(ranks)}, '
              f'{backend.n} rows {time.time() - t:.0f}s', flush=True)
        if left or files or len(scorer.plants) != 24:
            print(f'{d}: temporary files {left}, missing or empty {files}, {len(scorer.plants)} plants', file=sys.stderr)
            return 1
        open_db.cache_clear()
    return 0


if __name__ == '__main__':
    sys.exit(main())
