"""The proposers' data access as SQL over the normalised star schema (Tier B).

`Backend` answers scans from in-memory bitmaps over the pre-joined view, which
makes the benchmark fast but hides what a scan costs on a real database. This
backend answers the same calls (`marginals`, `deviation`, `count`) with DuckDB
queries that join store_sales to its dimensions on every call, over the planted
star schema written by `data.build(..., star=True)` to `db.duckdb`.

One scan = the context's rows, materialised once, then one categorical
`UNPIVOT ... GROUP BY` and one numeric threshold aggregate over them. It
returns exactly what `Backend.marginals` returns (tested), so a proposer makes
the same pool on either backend and Tier B measures only cost: wall-clock
seconds and rows read (the fact table's rows, joined, per scan).
"""
from __future__ import annotations

from pathlib import Path
import time

import duckdb

from query_data_predictor.react_ida_gonogo import Atom
from .backend import Cost, DeviationMixin
from .data import VIEW_SQL, load_manifest
from .schema import CATEGORICAL, NUMERIC, where_sql


class SQLBackend(DeviationMixin):
    def __init__(self, db_dir: Path, threads: int | None = None):
        self.db_dir = Path(db_dir)
        manifest, self.vocab, _ = load_manifest(self.db_dir)
        self.view = manifest.get('view', 'narrow')
        self.con = duckdb.connect(str(self.db_dir / 'db.duckdb'), read_only=True)
        self.con.execute('SET enable_progress_bar = false')
        if threads:
            self.con.execute(f'SET threads = {int(threads)}')
        _, wide_sql, _, _ = VIEW_SQL[self.view]
        self.con.execute(f"CREATE TEMP VIEW facts AS {wide_sql.replace('{fact}', 'store_sales_planted')}")
        self.cat = [c for c in CATEGORICAL if c in self.vocab.values]
        self.num = [c for c in NUMERIC if c in self.vocab.thresholds]
        self.atoms = self.vocab.atoms()
        self.n = self.con.execute('SELECT count(*) FROM store_sales_planted').fetchone()[0]
        self.cost = Cost()
        self.rows_read = 0
        self._marginals: dict = {}
        self.global_counts = self.marginals(())[1]

    def _log(self, t0: float, rows: int):
        self.cost.queries += 1
        self.cost.seconds += time.perf_counter() - t0
        self.rows_read += rows

    def count(self, atoms) -> int:
        t0 = time.perf_counter()
        out = self.con.execute(f'SELECT count(*) FROM facts WHERE {where_sql(atoms)}').fetchone()[0]
        self._log(t0, self.n)
        return int(out)

    def marginals(self, context) -> tuple[int, dict[Atom, int]]:
        key = frozenset(context)
        if key in self._marginals:
            return self._marginals[key]
        t0 = time.perf_counter()
        cols = ', '.join(self.cat + self.num)
        self.con.execute(f'CREATE OR REPLACE TEMP TABLE ctx AS SELECT {cols} FROM facts WHERE {where_sql(context)}')
        n_ctx = self.con.execute('SELECT count(*) FROM ctx').fetchone()[0]
        counts: dict[Atom, int] = {}
        if self.cat:
            rows = self.con.execute(
                f"SELECT name, value, count(*) FROM (UNPIVOT (SELECT {', '.join(self.cat)} FROM ctx) "
                f"ON COLUMNS(*) INTO NAME name VALUE value) GROUP BY ALL").fetchall()
            for name, value, k in rows:
                if k:
                    counts[Atom(name, 'eq', str(value))] = int(k)
        if self.num:
            exprs, keys = [], []
            for c in self.num:
                exprs.append(f'count({c})')
                keys.append((c, None))
                for t in self.vocab.thresholds[c]:
                    exprs.append(f'count(*) FILTER (WHERE {c} < {t!r})')
                    keys.append((c, t))
            vals = self.con.execute(f"SELECT {', '.join(exprs)} FROM ctx").fetchone()
            present = {}
            for (c, t), v in zip(keys, vals):
                if t is None:
                    present[c] = int(v)
                else:
                    counts[Atom(c, 'lt', repr(t))] = int(v)
                    counts[Atom(c, 'ge', repr(t))] = present[c] - int(v)
        self._log(t0, self.n)
        if len(self._marginals) > 512:
            self._marginals.clear()
        self._marginals[key] = (int(n_ctx), counts)
        return int(n_ctx), counts
