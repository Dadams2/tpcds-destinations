"""Build and mine shallow databases one at a time, before any parallel cell starts.

One process, one seed after another: `build_shallow` (dsdgen, planting, facts.parquet), then the two
mining caches every cell reads (`global_insights`, `generic_insights`). Cells that start afterwards
only read these files. Starting cells on databases that do not exist yet makes them build the same
database at once, and their temporary files collide (search-paper tpcds-dials-prereg.md, Deviations).

    python artifacts/dials-profiles-dev1/build_dbs.py --seeds 0 1 2 3 4 5 6 7 8 9

Seeds 100+ are held-out: they need --prereg naming a pre-registration with a `**Frozen` line.
"""
import argparse
from pathlib import Path
import sys
import time

from tpcds_destinations.backend import open_db
from tpcds_destinations.methods import global_insights
from tpcds_destinations.miners import generic_insights
from tpcds_destinations.shallow import ShallowConfig, build_shallow, plant_validity


def frozen(path) -> bool:
    return path is not None and path.is_file() and any(
        line.startswith('**Frozen') for line in path.read_text().splitlines())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--sf', type=float, default=1.0)
    ap.add_argument('--shallow-root', type=Path, default=Path('data/tpcds_shallow'))
    ap.add_argument('--prereg', type=Path, help='the frozen pre-registration a held-out run (seeds 100+) follows')
    args = ap.parse_args(argv)
    if any(s >= 100 for s in args.seeds) and not frozen(args.prereg):
        print('seeds 100+ need --prereg FILE, a pre-registration with a **Frozen line', file=sys.stderr)
        return 1
    for seed in args.seeds:
        t = time.time()
        d = build_shallow(args.sf, seed, ShallowConfig(), args.shallow_root)
        backend, _ = open_db(str(d))
        global_insights(backend)
        generic_insights(backend)
        v = plant_validity(d)
        left = sorted(p.name for p in d.glob('*.tmp'))
        files = [f for f in ('facts.parquet', 'manifest.json', 'global_insights_wracc.json', 'insight_generic.json')
                 if not (d / f).is_file() or (d / f).stat().st_size == 0]
        print(f'{d} valid {sum(x["valid"] for x in v.values())}/{len(v)} '
              f'rank1 {sum(x["rank"] == 1 for x in v.values())}/{len(v)} {time.time() - t:.0f}s', flush=True)
        if left or files:
            print(f'{d}: temporary files {left}, missing or empty {files}', file=sys.stderr)
            return 1
        open_db.cache_clear()
    return 0


if __name__ == '__main__':
    sys.exit(main())
