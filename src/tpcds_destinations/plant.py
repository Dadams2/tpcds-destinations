"""Planting destinations into store_sales by rewriting foreign keys and one measure.

Every plant lives in a context (two predicates on dimension attributes from
different tables) and edits only fact rows inside it, so referential integrity
holds and dimension tables are untouched:

- structural: rows are moved to demographics keys that carry a target value of
  a pattern attribute, keeping the other exposed demographics attributes;
- join_only: the same, on the income band reached through household
  demographics (a snowflake hop the simulated analyst never filters on before
  arriving);
- compositional: household-demographics keys are swapped between context rows,
  which aligns two attributes while leaving both marginals unchanged;
- distributional: a fraction of context rows get a net profit above the top
  vocabulary threshold.

Tier A (view 'A') adds two kinds that need the customer foreign key:

- join2: rows move to customers whose current household, income band,
  demographics or address carries the target value, two or three joins from
  the fact table (keeping the customer's own birth month and preferred flag, so
  context membership never changes);
- cross_comp: customer keys are swapped between context rows (within groups
  that agree on those customer attributes), aligning a sale-time demographic
  with a customer-path attribute while leaving both marginals unchanged.

Each plant's extension is its description (context AND pattern) evaluated on
the final data. A plant is kept only if, within its context, its pattern is the
strongest of its kind; otherwise the edit is reverted and another is drawn.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
import logging

import numpy as np
import pandas as pd

from query_data_predictor.react_ida_gonogo import Atom
from .schema import BY_NAME, FK_ATTRIBUTES, Vocabulary, description_mask

logger = logging.getLogger(__name__)

KINDS = ('structural', 'distributional', 'compositional', 'join_only')
CONTEXT_ATTRIBUTES = ['i_category', 'i_class', 'i_size', 'd_year', 'd_moy', 'd_qoy', 'ca_state', 'ca_gmt_offset',
                      'c_birth_month', 'c_preferred_cust_flag', 's_store_name']
STRUCTURAL_ATTRIBUTES = ['cd_marital_status', 'cd_education_status', 'cd_credit_rating', 'cd_dep_count',
                         'hd_buy_potential', 'hd_vehicle_count', 'hd_dep_count']
JOIN_ONLY_ATTRIBUTES = ['ib_lower_bound']
COMPOSITIONAL_PAIRS = [(a, b) for a in FK_ATTRIBUTES['ss_cdemo_sk'] for b in FK_ATTRIBUTES['ss_hdemo_sk'][:3]]
TAIL_MEASURE = 'ss_net_profit'

KINDS_A = KINDS + ('join2', 'cross_comp')
JOIN2_ATTRIBUTES = ['ch_buy_potential', 'ch_vehicle_count', 'ch_dep_count', 'cib_lower_bound',
                    'ccd_marital_status', 'ccd_education_status', 'ccd_credit_rating', 'cca_location_type']
CROSS_PAIRS = [(a, b) for a in ['cd_gender', 'cd_marital_status', 'cd_education_status', 'cd_credit_rating']
               for b in ['ch_buy_potential', 'ccd_marital_status', 'c_web_buyer', 'c_catalog_buyer']]
# Exposed attributes a key rewrite must keep (default: all others the key carries).
KEEP = {'ss_customer_sk': ['c_preferred_cust_flag', 'c_birth_month']}


@dataclass(frozen=True)
class PlantConfig:
    per_kind: int = 6
    context_support: tuple[float, float] = (0.002, 0.02)
    min_context_rows: int = 40
    max_overlap: float = 0.0  # contexts are disjoint, so plants cannot disturb each other
    structural_gain: float = 0.35  # added to the global rate of the target value, inside the context
    compositional_swap: float = 0.8  # share of possible swaps performed
    tail_fraction: float = 0.3
    max_attempts: int = 400
    context_attempts: int = 5000  # disjoint contexts get scarce for the last few plants
    kinds: tuple = KINDS

    @classmethod
    def for_view(cls, view: str, **kw) -> 'PlantConfig':
        """The narrow view plants 6 of each of 4 kinds; Tier A plants 4 of each of 6."""
        if view == 'A':
            return cls(**{'per_kind': 4, **kw, 'kinds': KINDS_A})
        return cls(**kw)


@dataclass
class Plant:
    plant_id: str
    kind: str
    context: list[Atom]
    pattern: list[Atom]
    context_rows: int
    extension_rows: int
    baseline_rate: float  # global rate of the pattern
    context_rate: float  # rate of the pattern inside the context after planting
    oracle_rank: int  # rank of the pattern among same-kind candidates in its context (1 = strongest)

    @property
    def atoms(self) -> list[Atom]:
        return self.context + self.pattern

    def to_json(self) -> dict:
        d = asdict(self)
        d['context'] = [asdict(a) for a in self.context]
        d['pattern'] = [asdict(a) for a in self.pattern]
        return d

    @classmethod
    def from_json(cls, d: dict) -> 'Plant':
        d = dict(d)
        d['context'] = [Atom(**a) for a in d['context']]
        d['pattern'] = [Atom(**a) for a in d['pattern']]
        return cls(**d)


class Planter:
    """Holds the fact frame, the exposed view and dimension lookups while plants are applied."""

    def __init__(self, fact: pd.DataFrame, wide: pd.DataFrame, dims: dict[str, pd.DataFrame],
                 vocab: Vocabulary, seed: int, config: PlantConfig = PlantConfig(), fk_attributes=FK_ATTRIBUTES):
        self.fact, self.wide, self.vocab, self.config = fact, wide, vocab, config
        self.fk_attributes = fk_attributes
        self.rng = np.random.default_rng([seed, 7])
        self.n = len(wide)
        self.dims = dims  # fk column -> frame indexed by key with that fk's exposed attributes (as text)
        self._lookup = {fk: self._index(fk) for fk in dims}
        self.contexts: list[np.ndarray] = []
        self.plants: list[Plant] = []

    def _index(self, fk: str) -> dict:
        """(attribute, other exposed values) -> {value: keys}."""
        dim = self.dims[fk]
        out = {}
        cols = list(dim.columns)
        for attr in cols:
            others = self._others(fk, attr)
            groups = dim.groupby(others + [attr], dropna=False, observed=True).groups
            table: dict = {}
            for key, idx in groups.items():
                *rest, value = key
                table.setdefault(tuple(rest), {}).setdefault(value, []).append(np.asarray(idx))
            out[attr] = {k: {v: np.concatenate(ix) for v, ix in vs.items()} for k, vs in table.items()}
        return out

    def _others(self, fk: str, attr: str) -> list[str]:
        cols = KEEP.get(fk, list(self.dims[fk].columns))
        return [c for c in cols if c != attr]

    # ------------------------------------------------------------ helpers

    def _mask(self, atoms) -> np.ndarray:
        return description_mask(self.wide, atoms)

    def _draw_context(self) -> tuple[list[Atom], np.ndarray] | None:
        attrs = [a for a in CONTEXT_ATTRIBUTES if a in self.vocab.values]
        lo, hi = self.config.context_support
        for _ in range(self.config.context_attempts):
            a1, a2 = self.rng.choice(attrs, size=2, replace=False)
            if BY_NAME[a1].table == BY_NAME[a2].table:
                continue
            atoms = [Atom(a, 'eq', str(self.rng.choice(self.vocab.values[a]))) for a in (a1, a2)]
            m = self._mask(atoms)
            k = int(m.sum())
            if k < self.config.min_context_rows or not lo <= k / self.n <= hi:
                continue
            if any((m & c).sum() > self.config.max_overlap * min(k, c.sum()) for c in self.contexts):
                continue
            return atoms, m
        return None

    def _keys(self, fk: str, rows: np.ndarray) -> np.ndarray:
        return self.fact[fk].to_numpy()[rows].astype(np.int64)

    def _set_fact(self, col: str, rows: np.ndarray, values: np.ndarray):
        arr = self.fact[col].to_numpy(copy=True)
        arr[rows] = values
        self.fact[col] = arr

    def _set_keys(self, fk: str, rows: np.ndarray, keys: np.ndarray) -> dict:
        """Point fact rows at new keys and refresh the exposed attributes; returns an undo record."""
        cols = self.fk_attributes[fk]
        undo = {'fk': fk, 'rows': rows, 'keys': self._keys(fk, rows),
                'values': {c: self.wide[c].to_numpy()[rows].copy() for c in cols}}
        self._set_fact(fk, rows, keys)
        new = self.dims[fk].loc[keys, cols]
        for c in cols:
            self._assign(c, rows, new[c].to_numpy())
        return undo

    def _assign(self, col: str, rows: np.ndarray, values: np.ndarray):
        s = self.wide[col]
        if isinstance(s.dtype, pd.CategoricalDtype):
            codes = s.cat.codes.to_numpy().copy()
            codes[rows] = pd.Categorical(values, categories=s.cat.categories).codes
            self.wide[col] = pd.Categorical.from_codes(codes, categories=s.cat.categories)
        else:
            arr = s.to_numpy(copy=True)
            arr[rows] = values
            self.wide[col] = arr

    def _undo(self, undo: dict):
        if 'measure' in undo:
            self._set_fact(TAIL_MEASURE, undo['rows'], undo['old'])
            self._assign(TAIL_MEASURE, undo['rows'], undo['old'])
            return
        fk, rows = undo['fk'], undo['rows']
        self._set_fact(fk, rows, undo['keys'])
        for c, v in undo['values'].items():
            self._assign(c, rows, v)

    def _rate(self, atom: Atom, within: np.ndarray | None = None) -> float:
        m = self._mask([atom])
        if within is None:
            return float(m.mean())
        return float(m[within].mean()) if within.any() else 0.0

    def _structural_rank(self, ctx: np.ndarray, target: Atom, pool: list[str]) -> int:
        """Rank of target by (rate in context - global rate) among values of the pool attributes."""
        scores = []
        for attr in pool:
            s_ctx = self.wide[attr][ctx].value_counts(normalize=True)
            s_all = self.wide[attr].value_counts(normalize=True)
            for v, r in s_ctx.items():
                scores.append(((attr, str(v)), r - s_all.get(v, 0.0)))
        scores.sort(key=lambda x: -x[1])
        keys = [k for k, _ in scores]
        return keys.index((target.field, target.term)) + 1 if (target.field, target.term) in keys else len(keys) + 1

    def _compositional_rank(self, ctx: np.ndarray, a: Atom, b: Atom, pairs=None) -> int:
        """Rank of (a, b) by within-context dependence P(a,b|C) - P(a|C)P(b|C) over all pool pairs."""
        sub = self.wide.loc[ctx]
        scores = []
        for x, y in pairs or COMPOSITIONAL_PAIRS:
            joint = pd.crosstab(sub[x].astype(str), sub[y].astype(str), normalize=True)
            px, py = joint.sum(1), joint.sum(0)
            dep = joint - np.outer(px, py)
            for (vx, vy), d in dep.stack().items():
                scores.append(((x, str(vx), y, str(vy)), d))
        scores.sort(key=lambda t: -t[1])
        key = (a.field, a.term, b.field, b.term)
        keys = [k for k, _ in scores]
        return keys.index(key) + 1 if key in keys else len(keys) + 1

    # ---------------------------------------------------------- plant kinds

    def _structural(self, ctx_atoms, ctx, pool, kind) -> tuple[list[Atom], dict, int] | None:
        attr = str(self.rng.choice(pool))
        fk = next(f for f, cols in self.fk_attributes.items() if attr in cols)
        values = [v for v in self.vocab.values[attr] if 0.03 <= self._rate(Atom(attr, 'eq', v)) <= 0.45]
        if not values:
            return None
        target = Atom(attr, 'eq', str(self.rng.choice(values)))
        p0 = self._rate(target)
        goal = min(0.9, p0 + self.config.structural_gain)
        hit = self._mask([target])
        have_key = self.fact[fk].notna().to_numpy()
        movable = np.flatnonzero(ctx & ~hit & have_key)
        need = int(np.ceil(goal * ctx.sum() - (ctx & hit).sum()))
        if need <= 0 or len(movable) < need:
            return None
        rows = np.sort(self.rng.choice(movable, size=need, replace=False))
        lookup = self._lookup[fk][attr]
        others = self._others(fk, attr)
        current = self.dims[fk].loc[self._keys(fk, rows), others]
        all_with = self.dims[fk].index[(self.dims[fk][attr] == target.term).to_numpy()].to_numpy()
        keys = np.empty(len(rows), dtype=np.int64)
        for i, rest in enumerate(current.itertuples(index=False, name=None)):
            options = lookup.get(tuple(rest), {}).get(target.term)
            if options is None:
                options = all_with
            keys[i] = options[self.rng.integers(len(options))]
        undo = self._set_keys(fk, rows, keys)
        rank = self._structural_rank(ctx, target, pool if kind in ('join_only', 'join2') else STRUCTURAL_ATTRIBUTES)
        return [target], undo, rank

    def _compositional(self, ctx_atoms, ctx) -> tuple[list[Atom], dict, int] | None:
        x, y = COMPOSITIONAL_PAIRS[self.rng.integers(len(COMPOSITIONAL_PAIRS))]
        vx = [v for v in self.vocab.values[x] if 0.1 <= self._rate(Atom(x, 'eq', v)) <= 0.6]
        vy = [v for v in self.vocab.values[y] if 0.1 <= self._rate(Atom(y, 'eq', v)) <= 0.6]
        if not vx or not vy:
            return None
        a, b = Atom(x, 'eq', str(self.rng.choice(vx))), Atom(y, 'eq', str(self.rng.choice(vy)))
        ma, mb = self._mask([a]), self._mask([b])
        keyed = self.fact['ss_hdemo_sk'].notna().to_numpy()
        r1 = np.flatnonzero(ctx & ma & ~mb & keyed)
        r2 = np.flatnonzero(ctx & ~ma & mb & keyed)
        n = int(self.config.compositional_swap * min(len(r1), len(r2)))
        if n < 5:
            return None
        r1 = np.sort(self.rng.choice(r1, size=n, replace=False))
        r2 = np.sort(self.rng.choice(r2, size=n, replace=False))
        k1, k2 = self._keys('ss_hdemo_sk', r1), self._keys('ss_hdemo_sk', r2)
        rows = np.concatenate([r1, r2])
        undo = self._set_keys('ss_hdemo_sk', rows, np.concatenate([k2, k1]).astype(np.int64))
        return [a, b], undo, self._compositional_rank(ctx, a, b)

    def _cross_comp(self, ctx_atoms, ctx) -> tuple[list[Atom], dict, int] | None:
        """Swap customer keys between context rows so a sale-time demographic and a customer-path
        attribute co-occur, within groups that agree on the customer's own attributes."""
        x, y = CROSS_PAIRS[self.rng.integers(len(CROSS_PAIRS))]
        vx = [v for v in self.vocab.values.get(x, []) if 0.1 <= self._rate(Atom(x, 'eq', v)) <= 0.6]
        vy = [v for v in self.vocab.values.get(y, []) if 0.1 <= self._rate(Atom(y, 'eq', v)) <= 0.6]
        if not vx or not vy:
            return None
        a, b = Atom(x, 'eq', str(self.rng.choice(vx))), Atom(y, 'eq', str(self.rng.choice(vy)))
        ma, mb = self._mask([a]), self._mask([b])
        keyed = self.fact['ss_customer_sk'].notna().to_numpy()
        group = self.wide[KEEP['ss_customer_sk'][0]].astype(str)
        for c in KEEP['ss_customer_sk'][1:]:
            group = group + '|' + self.wide[c].astype(str)
        r1_all = np.flatnonzero(ctx & ma & ~mb & keyed)
        r2_all = np.flatnonzero(ctx & ~ma & mb & keyed)
        g1, g2 = group.iloc[r1_all].to_numpy(), group.iloc[r2_all].to_numpy()
        r1, r2 = [], []
        for g in sorted(set(g1) & set(g2)):
            c1, c2 = r1_all[g1 == g], r2_all[g2 == g]
            n = int(self.config.compositional_swap * min(len(c1), len(c2)))
            if n:
                r1.append(self.rng.choice(c1, size=n, replace=False))
                r2.append(self.rng.choice(c2, size=n, replace=False))
        if not r1 or sum(len(r) for r in r1) < 5:
            return None
        r1, r2 = np.concatenate(r1), np.concatenate(r2)
        k1, k2 = self._keys('ss_customer_sk', r1), self._keys('ss_customer_sk', r2)
        rows = np.concatenate([r1, r2])
        order = np.argsort(rows, kind='stable')
        keys = np.concatenate([k2, k1]).astype(np.int64)
        undo = self._set_keys('ss_customer_sk', rows[order], keys[order])
        return [a, b], undo, self._compositional_rank(ctx, a, b, CROSS_PAIRS)

    def _distributional(self, ctx_atoms, ctx) -> tuple[list[Atom], dict, int] | None:
        threshold = max(self.vocab.thresholds[TAIL_MEASURE])
        x = self.wide[TAIL_MEASURE].to_numpy(dtype=float)
        candidates = np.flatnonzero(ctx & ~(x >= threshold))
        n = int(np.ceil(self.config.tail_fraction * ctx.sum()))
        if len(candidates) < n:
            return None
        rows = np.sort(self.rng.choice(candidates, size=n, replace=False))
        new = np.round(threshold * self.rng.uniform(1.1, 2.0, size=n), 2)
        undo = {'measure': True, 'rows': rows, 'old': x[rows].copy()}
        self._set_fact(TAIL_MEASURE, rows, new)
        self._assign(TAIL_MEASURE, rows, new)
        target = Atom(TAIL_MEASURE, 'ge', repr(threshold))
        # Rank of this context's tail rate among the tail rates of all planted-so-far contexts is not
        # meaningful; instead require the tail to be far above its global rate.
        rate_ctx, rate_all = self._rate(target, ctx), self._rate(target)
        return [target], undo, 1 if rate_ctx >= 3 * rate_all else 2

    # ---------------------------------------------------------------- run

    def plant_all(self) -> list[Plant]:
        order = [k for _ in range(self.config.per_kind) for k in self.config.kinds]
        for i, kind in enumerate(order):
            for _ in range(self.config.max_attempts):
                drawn = self._draw_context()
                if drawn is None:
                    raise RuntimeError(f'No admissible context left for plant {i} ({kind})')
                ctx_atoms, ctx = drawn
                if kind == 'structural':
                    out = self._structural(ctx_atoms, ctx, STRUCTURAL_ATTRIBUTES, kind)
                elif kind == 'join_only':
                    out = self._structural(ctx_atoms, ctx, JOIN_ONLY_ATTRIBUTES, kind)
                elif kind == 'compositional':
                    out = self._compositional(ctx_atoms, ctx)
                elif kind == 'join2':
                    out = self._structural(ctx_atoms, ctx, JOIN2_ATTRIBUTES, kind)
                elif kind == 'cross_comp':
                    out = self._cross_comp(ctx_atoms, ctx)
                else:
                    out = self._distributional(ctx_atoms, ctx)
                if out is None:
                    continue
                pattern, undo, rank = out
                if rank != 1:
                    self._undo(undo)
                    continue
                ext = self._mask(ctx_atoms + pattern)
                base = float(self._mask(pattern).mean())
                self.plants.append(Plant(f'p{i:02d}', kind, ctx_atoms, pattern, int(ctx.sum()), int(ext.sum()),
                                         base, float(ext.sum() / ctx.sum()), rank))
                self.contexts.append(ctx)
                break
            else:
                raise RuntimeError(f'Could not plant {kind} destination {i}')
        return self.plants

    def recheck(self) -> list[int]:
        """Oracle ranks on the final data; later plants may in principle disturb earlier ones."""
        ranks = []
        for p, ctx in zip(self.plants, self.contexts):
            if p.kind == 'structural':
                ranks.append(self._structural_rank(ctx, p.pattern[0], STRUCTURAL_ATTRIBUTES))
            elif p.kind == 'join_only':
                ranks.append(self._structural_rank(ctx, p.pattern[0], JOIN_ONLY_ATTRIBUTES))
            elif p.kind == 'compositional':
                ranks.append(self._compositional_rank(ctx, *p.pattern))
            elif p.kind == 'join2':
                ranks.append(self._structural_rank(ctx, p.pattern[0], JOIN2_ATTRIBUTES))
            elif p.kind == 'cross_comp':
                ranks.append(self._compositional_rank(ctx, *p.pattern, pairs=CROSS_PAIRS))
            else:
                t = p.pattern[0]
                ranks.append(1 if self._rate(t, ctx) >= 3 * self._rate(t) else 2)
        return ranks
