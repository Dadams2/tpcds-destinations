"""Generate TPC-DS with DuckDB, plant destinations, and cache the exposed fact view as Parquet."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import logging
import os
from pathlib import Path

import duckdb
import pandas as pd

from .plant import Plant, PlantConfig, Planter
from .schema import (CATEGORICAL, CUSTOMER_SQL, FACT_SQL, FACT_SQL_A, FK_ATTRIBUTES, FK_ATTRIBUTES_A, NUMERIC,
                     WIDE_SQL, WIDE_SQL_A, Vocabulary)

logger = logging.getLogger(__name__)
DEFAULT_ROOT = Path('data/tpcds_dest')

DIM_SQL = {
    'ss_cdemo_sk': """SELECT cd_demo_sk AS k, cd_gender::VARCHAR AS cd_gender,
                             cd_marital_status::VARCHAR AS cd_marital_status,
                             cd_education_status::VARCHAR AS cd_education_status,
                             cd_credit_rating::VARCHAR AS cd_credit_rating, cd_dep_count::VARCHAR AS cd_dep_count
                      FROM customer_demographics""",
    'ss_hdemo_sk': """SELECT hd_demo_sk AS k, hd_buy_potential::VARCHAR AS hd_buy_potential,
                             hd_vehicle_count::VARCHAR AS hd_vehicle_count, hd_dep_count::VARCHAR AS hd_dep_count,
                             ib_lower_bound::VARCHAR AS ib_lower_bound
                      FROM household_demographics LEFT JOIN income_band ON hd_income_band_sk = ib_income_band_sk""",
}


DIM_SQL_A = {**DIM_SQL, 'ss_customer_sk': CUSTOMER_SQL}

# Per view: the fact query, the exposed-view query, dimension lookups and planter-rewritable keys.
VIEW_SQL = {
    'narrow': (FACT_SQL, WIDE_SQL, DIM_SQL, FK_ATTRIBUTES),
    'A': (FACT_SQL_A, WIDE_SQL_A.replace('{customers}', CUSTOMER_SQL), DIM_SQL_A, FK_ATTRIBUTES_A),
}


def _source_hash() -> str:
    h = hashlib.sha256()
    here = Path(__file__).parent
    for name in ('schema.py', 'plant.py', 'data.py'):
        h.update((here / name).read_bytes())
    return h.hexdigest()


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


# Tables the view joins, copied into db.duckdb for the SQL backend (Tier B); column lists keep the
# copies small where only a key is used.
STAR_TABLES = {
    'narrow': ['item', 'date_dim', 'store', 'customer', 'customer_address', 'customer_demographics',
               'household_demographics', 'income_band'],
    'A': ['item', 'date_dim', 'time_dim', 'promotion', 'store', 'customer', 'customer_address',
          'customer_demographics', 'household_demographics', 'income_band', 'store_returns', 'reason',
          'web_sales:ws_bill_customer_sk', 'catalog_sales:cs_bill_customer_sk'],
}


def cache_dir(sf: float, seed: int, config: PlantConfig = PlantConfig(), root: Path = DEFAULT_ROOT,
              view: str = 'narrow', star: bool = False) -> Path:
    key = {'sf': sf, 'seed': seed, 'config': asdict(config), 'duckdb': duckdb.__version__,
           'source': _source_hash()}
    if view != 'narrow':
        key['view'] = view
    if star:
        key['star'] = True
    key = json.dumps(key, sort_keys=True)
    tag = '' if view == 'narrow' else f'{view}_'
    return Path(root) / f'{tag}sf{sf:g}_seed{seed}_{hashlib.sha256(key.encode()).hexdigest()[:10]}'


def build(sf: float, seed: int, config: PlantConfig = PlantConfig(), root: Path = DEFAULT_ROOT,
          view: str = 'narrow', star: bool = False) -> Path:
    """Build (or reuse) one planted database. Returns its directory: facts.parquet and manifest.json,
    and with star=True also db.duckdb (the planted star schema, for the SQL backend)."""
    fact_sql, wide_sql, dim_sql, fk_attributes = VIEW_SQL[view]
    out = cache_dir(sf, seed, config, root, view, star)
    if (out / 'manifest.json').exists():
        return out
    out.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    con.execute('INSTALL tpcds; LOAD tpcds')
    con.execute(f'CALL dsdgen(sf={sf})')
    fact = con.execute(fact_sql).df()
    con.register('fact_unplanted', fact)
    wide = con.execute(wide_sql.replace('{fact}', 'fact_unplanted')).df()
    vocab = Vocabulary.from_frame(wide)
    dims = {fk: con.execute(sql).df().set_index('k') for fk, sql in dim_sql.items()}
    for fk, cols in fk_attributes.items():
        for c in cols:
            cats = sorted(set(dims[fk][c].dropna()) | set(wide[c].dropna()))
            wide[c] = pd.Categorical(wide[c], categories=cats)
            dims[fk][c] = pd.Categorical(dims[fk][c], categories=cats)
    for c in CATEGORICAL:
        if c in wide and not isinstance(wide[c].dtype, pd.CategoricalDtype):
            wide[c] = wide[c].astype('category')

    planter = Planter(fact, wide, dims, vocab, seed, config, fk_attributes)
    plants = planter.plant_all()
    final_ranks = planter.recheck()

    con.register('fact_planted', planter.fact)
    tmp = out / 'facts.parquet.tmp'
    con.execute(f"COPY ({wide_sql.replace('{fact}', 'fact_planted')}) TO '{tmp}' (FORMAT parquet)")
    os.replace(tmp, out / 'facts.parquet')
    if star:
        db = out / 'db.duckdb.tmp'
        db.unlink(missing_ok=True)
        con.execute(f"ATTACH '{db}' AS star")
        con.execute('CREATE TABLE star.store_sales_planted AS SELECT * FROM fact_planted ORDER BY row_id')
        for spec in STAR_TABLES[view]:
            table, _, column = spec.partition(':')
            con.execute(f'CREATE TABLE star.{table} AS SELECT {column or "*"} FROM {table}')
        con.execute('DETACH star')
        os.replace(db, out / 'db.duckdb')
    manifest = {
        'sf': sf, 'seed': seed, 'view': view, 'star': star, 'config': asdict(config), 'rows': len(fact),
        'duckdb': duckdb.__version__, 'source_sha256': _source_hash(),
        'facts_sha256': _sha256(out / 'facts.parquet'),
        'vocabulary': vocab.to_json(),
        'plants': [p.to_json() for p in plants],
        'final_oracle_ranks': final_ranks,
    }
    tmp = out / 'manifest.json.tmp'
    tmp.write_text(json.dumps(manifest, indent=1))
    os.replace(tmp, out / 'manifest.json')
    logger.info('Built %s: %d rows, %d plants', out, len(fact), len(plants))
    return out


def _build_one(args) -> str:
    return str(build(*args))


def main(argv=None) -> int:
    """Prebuild databases in parallel, e.g. before a sweep: python -m ...tpcds_destinations.data --sf 1 --seeds 0 1 2"""
    import argparse
    from concurrent.futures import ProcessPoolExecutor
    ap = argparse.ArgumentParser(description='Build planted TPC-DS databases')
    ap.add_argument('--sf', type=float, default=1.0)
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--per-kind', type=int, default=None, help='default: 6 (narrow) or 4 (Tier A)')
    ap.add_argument('--root', type=Path, default=DEFAULT_ROOT)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--view', default='narrow', choices=list(VIEW_SQL))
    ap.add_argument('--star', action='store_true', help='also write the planted star schema (Tier B)')
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format='%(message)s')
    config = PlantConfig.for_view(args.view, **({'per_kind': args.per_kind} if args.per_kind else {}))
    jobs = [(args.sf, s, config, args.root, args.view, args.star) for s in args.seeds]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for path in pool.map(_build_one, jobs):
            print(path)
    return 0


def load_manifest(path: Path) -> tuple[dict, Vocabulary, list[Plant]]:
    m = json.loads((Path(path) / 'manifest.json').read_text())
    return m, Vocabulary.from_json(m['vocabulary']), [Plant.from_json(p) for p in m['plants']]


if __name__ == '__main__':
    import sys
    sys.exit(main())
