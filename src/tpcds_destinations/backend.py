"""Data access for methods (no plant information) and for scoring (with it).

`Backend` is an in-memory column store over the fact view: categorical codes,
numeric arrays and cached predicate bitmaps. It answers the queries methods
issue (counts, per-context value counts, deterministic samples) and logs how
many it answered and how long they took. DuckDB is used only for the one-off
history-free subgroup search, which needs a GROUP BY over pairs of attributes.

`Scorer` adds the plants and is used only by the runner and the simulator.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import time

import duckdb
import numpy as np
import pandas as pd

from query_data_predictor.react_ida_gonogo import Atom
from .data import load_manifest
from .plant import Plant
from .schema import CATEGORICAL, NUMERIC, atom_mask


@dataclass
class Cost:
    queries: int = 0
    seconds: float = 0.0


def _mix(x: np.ndarray, seed: int) -> np.ndarray:
    """splitmix64 of row ids, for deterministic pseudo-random sampling."""
    with np.errstate(over='ignore'):
        z = x.astype(np.uint64) + np.uint64((0x9E3779B97F4A7C15 * (int(seed) + 1)) % (1 << 64))
        z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
        z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
        return z ^ (z >> np.uint64(31))


class DeviationMixin:
    """In-context deviation from `marginals`, shared by the bitmap and SQL backends."""

    def deviation(self, context) -> dict[Atom, float]:
        """Over-representation of each atom in the context relative to the whole table.

        (P(a | C) - P(a)) * sqrt(P(a | C)), zero for atoms on attributes the context
        already constrains and for atoms the context leaves empty or unchanged.
        """
        n_ctx, counts = self.marginals(context)
        fixed = {a.field for a in context}
        out = {}
        for a in self.atoms:
            if a.field in fixed or n_ctx == 0:
                continue
            k = counts.get(a, 0)
            if k == 0 or k == n_ctx:
                continue
            p = k / n_ctx
            out[a] = (p - self.global_counts.get(a, 0) / self.n) * np.sqrt(p)
        return out


class Backend(DeviationMixin):
    def __init__(self, db_dir: Path):
        self.db_dir = Path(db_dir)
        manifest, self.vocab, _ = load_manifest(self.db_dir)
        frame = pd.read_parquet(self.db_dir / 'facts.parquet')
        if not (frame.row_id.to_numpy() == np.arange(len(frame))).all():
            raise ValueError('facts.parquet must be ordered by row_id')
        for c in [c for c in CATEGORICAL if c in frame]:  # the attributes of this database's view
            frame[c] = frame[c].astype('category')
        self.frame = frame
        self.n = len(frame)
        self.cat = [c for c in CATEGORICAL if c in self.vocab.values]
        self.num = [c for c in NUMERIC if c in self.vocab.thresholds]
        self.atoms = self.vocab.atoms()
        self._codes = {c: frame[c].cat.codes.to_numpy().astype(np.int32) for c in self.cat}
        self._cats = {c: [str(v) for v in frame[c].cat.categories] for c in self.cat}
        self._nums = {c: frame[c].to_numpy(dtype=float) for c in self.num}
        self._atom_bits: dict[Atom, np.ndarray] = {}
        self._desc_bits: dict[frozenset, np.ndarray] = {}
        self._marginals: dict = {}
        self._con = None
        self.cost = Cost()
        self.global_counts = self.marginals(())[1]

    # ------------------------------------------------------------ bitmaps

    def atom_bits(self, atom: Atom) -> np.ndarray:
        bits = self._atom_bits.get(atom)
        if bits is None:
            bits = np.packbits(atom_mask(self.frame, atom))
            self._atom_bits[atom] = bits
        return bits

    def bits(self, atoms) -> np.ndarray:
        key = frozenset(atoms)
        out = self._desc_bits.get(key)
        if out is None:
            out = np.packbits(np.ones(self.n, dtype=bool))
            for a in key:
                out = out & self.atom_bits(a)
            if len(self._desc_bits) > 1024:  # 360 KB each at SF1
                self._desc_bits.clear()
            self._desc_bits[key] = out
        return out

    def mask(self, atoms) -> np.ndarray:
        return np.unpackbits(self.bits(atoms), count=self.n).astype(bool)

    @staticmethod
    def popcount(bits: np.ndarray) -> int:
        return int(np.bitwise_count(bits).sum())

    # ------------------------------------------------------------ queries

    def _log(self, t0: float):
        self.cost.queries += 1
        self.cost.seconds += time.perf_counter() - t0

    def count(self, atoms) -> int:
        t0 = time.perf_counter()
        out = self.popcount(self.bits(atoms))
        self._log(t0)
        return out

    def marginals(self, context) -> tuple[int, dict[Atom, int]]:
        """Rows in the context and, for every vocabulary atom, rows in context AND atom."""
        key = frozenset(context)
        if key in self._marginals:
            return self._marginals[key]
        t0 = time.perf_counter()
        m = self.mask(context) if context else None
        counts: dict[Atom, int] = {}
        for c in self.cat:
            codes = self._codes[c] if m is None else self._codes[c][m]
            bc = np.bincount(codes[codes >= 0], minlength=len(self._cats[c]))
            for v, k in zip(self._cats[c], bc):
                if k:
                    counts[Atom(c, 'eq', v)] = int(k)
        for c in self.num:
            x = self._nums[c] if m is None else self._nums[c][m]
            x = np.sort(x[~np.isnan(x)])
            for t in self.vocab.thresholds[c]:
                below = int(np.searchsorted(x, t, side='left'))
                counts[Atom(c, 'lt', repr(t))] = below
                counts[Atom(c, 'ge', repr(t))] = len(x) - below
        n_ctx = self.n if m is None else int(m.sum())
        self._log(t0)
        if len(self._marginals) > 512:
            self._marginals.clear()
        self._marginals[key] = (n_ctx, counts)
        return n_ctx, counts

    def sample_mask(self, mask: np.ndarray, seed: int, limit: int) -> pd.DataFrame:
        """A deterministic pseudo-random sample of the rows in a mask, indexed by row_id."""
        t0 = time.perf_counter()
        idx = np.flatnonzero(mask)
        if len(idx) > limit:
            keys = _mix(idx, seed)
            part = np.argpartition(keys, limit)[:limit]
            idx = idx[part[np.argsort(keys[part], kind='stable')]]
        else:
            idx = idx[np.argsort(_mix(idx, seed), kind='stable')]
        out = self.frame.iloc[idx].set_index('row_id')
        self._log(t0)
        return out

    def sample(self, atoms, seed: int, limit: int = 200, exclude: tuple[int, ...] = ()) -> pd.DataFrame:
        m = self.mask(atoms)
        if exclude:
            m[list(exclude)] = False
        return self.sample_mask(m, seed, limit)

    def sql(self, query: str) -> list[tuple]:
        """SQL over the fact view (as table `facts`), for one-off precomputation."""
        if self._con is None:
            self._con = duckdb.connect()
            self._con.execute('SET enable_progress_bar = false')
            self._con.register('facts', self.frame)
        t0 = time.perf_counter()
        out = self._con.execute(query).fetchall()
        self._log(t0)
        return out


class Scorer:
    """Scoring access: knows the plants. Never handed to a method."""

    def __init__(self, backend: Backend):
        self.backend = backend
        _, _, self.plants = load_manifest(backend.db_dir)
        self.by_id = {p.plant_id: p for p in self.plants}
        self._valid: dict[frozenset, bool] = {}
        self._targets: dict[frozenset, tuple] = {}
        self._counts: dict[frozenset, int] = {}

    def valid(self, atoms, min_rows: int = 40, min_lift: float = 1.5, alpha: float = 1e-3) -> bool:
        """Is the description a significant pattern, planted or not?

        True if some predicate p in it is over-represented in the rest of the
        description C: |C| >= min_rows, lift P(p | C) / P(p) >= min_lift and a
        one-sided binomial test of the count of p within C gives p < alpha. This is
        the same kind of test the planter's oracle check uses, applied to any
        candidate, so real patterns that were not planted earn credit.
        """
        from scipy.stats import binom
        key = frozenset(atoms)
        if key in self._valid:
            return self._valid[key]
        b = self.backend
        ok = False
        if len(key) >= 2:
            k = b.popcount(b.bits(key))
            for p in key:
                n_c = b.popcount(b.bits(key - {p}))
                p0 = b.popcount(b.atom_bits(p)) / b.n
                if n_c < min_rows or p0 <= 0 or k == 0:
                    continue
                if (k / n_c) / p0 >= min_lift and binom.sf(k - 1, n_c, p0) < alpha:
                    ok = True
                    break
        if len(self._valid) > 20000:
            self._valid.clear()
        self._valid[key] = ok
        return ok

    def _target_index(self, target) -> tuple[np.ndarray, np.ndarray, int]:
        """Non-zero bytes of a target's bitmap: targets are small, so intersections only touch these."""
        key = frozenset(target)
        got = self._targets.get(key)
        if got is None:
            tb = self.backend.bits(target)
            nz = np.flatnonzero(tb)
            got = (nz, tb[nz], int(np.bitwise_count(tb[nz]).sum()))
            self._targets[key] = got
        return got

    def _count(self, atoms) -> int:
        key = frozenset(atoms)
        n = self._counts.get(key)
        if n is None:
            n = self.backend.popcount(self.backend.bits(atoms))
            if len(self._counts) > 50000:
                self._counts.clear()
            self._counts[key] = n
        return n

    def jaccard(self, candidates: list[tuple[Atom, ...]], target: tuple[Atom, ...]) -> list[float]:
        nz, tvals, t_count = self._target_index(target)
        out = []
        for c in candidates:
            inter = int(np.bitwise_count(self.backend.bits(c)[nz] & tvals).sum())
            union = self._count(c) + t_count - inter
            out.append(inter / union if union else 0.0)
        return out

    def unseen_recall(self, candidate: tuple[Atom, ...], target: tuple[Atom, ...], seen: set[int]) -> float:
        """Share of the target's rows never displayed that the candidate also selects."""
        b = self.backend
        unseen = np.ones(b.n, dtype=bool)
        unseen[list(seen)] = False
        t = b.bits(target) & np.packbits(unseen)
        total = b.popcount(t)
        return b.popcount(t & b.bits(candidate)) / total if total else 0.0

    def panel(self, plant: Plant, seed: int, sizes=(15, 10, 50)) -> tuple[pd.DataFrame, set[int]]:
        """v2-style evaluation result: extension rows, in-context rows outside it, and background."""
        b = self.backend
        ext, ctx = b.mask(plant.atoms), b.mask(plant.context)
        parts = [b.sample_mask(ext, seed, sizes[0]),
                 b.sample_mask(ctx & ~ext, seed + 1, sizes[1]),
                 b.sample_mask(~ctx, seed + 2, sizes[2])]
        panel = pd.concat(parts)
        order = np.argsort(_mix(panel.index.to_numpy(), seed + 3), kind='stable')
        return panel.iloc[order], set(parts[0].index)


@lru_cache(maxsize=2)  # about 1 GB per SF1 database per worker
def open_db(db_dir: str) -> tuple[Backend, Scorer]:
    b = Backend(Path(db_dir))
    return b, Scorer(b)
