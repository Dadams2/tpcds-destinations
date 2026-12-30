"""History-free insight miners: candidates that ignore the analyst's trajectory.

- `insight_generic`: QuickInsights-style search over every (two-predicate
  subspace) x (breakdown value) pair, scored by WRAcc. It uses only the schema:
  the two subspace attributes come from different tables, and breakdowns from
  a third table (same-table attributes are often functionally dependent). It
  is not told which attributes the planter uses.
- `subgroup_beam`: standard subgroup discovery with pysubgroup (beam search,
  WRAcc, depth 2 over context attributes) for each candidate pattern
  predicate, on a seeded 50K-row sample (about 6 s per target at SF1). Like `insight_global` it is told the
  planter's attribute roles; it checks that result with a standard tool.

Both are computed once per database and cached next to it.
"""
from __future__ import annotations

import json
import os

import numpy as np

from query_data_predictor.react_ida_gonogo import Atom
from .methods import Context, Scored, _dedupe
from .plant import CONTEXT_ATTRIBUTES, JOIN_ONLY_ATTRIBUTES, STRUCTURAL_ATTRIBUTES, TAIL_MEASURE
from .schema import BY_NAME

MIN_ROWS = 40
_CACHE: dict[tuple[str, str], list] = {}


def _cached(backend, name: str, compute) -> list[Scored]:
    key = (str(backend.db_dir), name)
    if key in _CACHE:
        return _CACHE[key]
    path = backend.db_dir / f'{name}.json'
    if path.exists():
        out = [(tuple(Atom(**a) for a in d), s) for d, s in json.loads(path.read_text())]
    else:
        out = compute()
        tmp = path.with_suffix(f'.{os.getpid()}.tmp')
        tmp.write_text(json.dumps([[[a.__dict__ for a in d], s] for d, s in out]))
        os.replace(tmp, path)
    _CACHE[key] = out
    return out


def generic_insights(backend, limit: int = 200) -> list[Scored]:
    def compute():
        b = backend
        cats = [c for c in b.cat]
        breakdowns = {c: (b._codes[c], b._cats[c]) for c in cats}
        # Measures enter as binary tail breakdowns at their top three thresholds.
        tails = {}
        for m in b.num:
            for t in sorted(b.vocab.thresholds[m])[-3:]:
                x = b._nums[m]
                tails[(m, t)] = np.where(np.isnan(x), -1, (x >= t).astype(np.int32))
        found = []
        n = b.n
        for i, a1 in enumerate(cats):
            for a2 in cats[i + 1:]:
                if BY_NAME[a1].table == BY_NAME[a2].table:
                    continue
                c1, c2 = b._codes[a1], b._codes[a2]
                k2 = len(b._cats[a2])
                ok = (c1 >= 0) & (c2 >= 0)
                sub = np.where(ok, c1.astype(np.int64) * k2 + c2, -1)
                sizes = np.bincount(sub[ok], minlength=len(b._cats[a1]) * k2)
                big = np.flatnonzero(sizes >= MIN_ROWS)
                if not len(big):
                    continue
                keep = ok & np.isin(sub, big)
                tables = {BY_NAME[a1].table, BY_NAME[a2].table}
                items = [(c, codes, vals) for c, (codes, vals) in breakdowns.items() if BY_NAME[c].table not in tables]
                items += [((m, t), codes, ['lt', 'ge']) for (m, t), codes in tails.items()]
                for bname, codes, vals in items:
                    kb = len(vals)
                    m = keep & (codes >= 0)
                    joint = np.bincount(sub[m] * kb + codes[m], minlength=len(sizes) * kb).reshape(len(sizes), kb)
                    marg = np.bincount(codes[codes >= 0], minlength=kb) / n
                    ns = sizes[big][:, None].astype(float)
                    score = ns / n * (joint[big] / ns - marg[None, :])
                    if isinstance(bname, tuple):
                        score[:, 0] = 0  # only the upper tail is a pattern
                    flat = np.flatnonzero(score > 0)
                    if len(flat) > limit:
                        flat = flat[np.argpartition(-score.ravel()[flat], limit)[:limit]]
                    for f in flat:
                        s_i, v = divmod(int(f), kb)
                        found.append((int(big[s_i]), a1, a2, bname, v, float(score[s_i, v])))
        found.sort(key=lambda x: -x[-1])
        out, seen = [], set()
        for s, a1, a2, bname, v, score in found[: limit * 6]:
            k2 = len(backend._cats[a2])
            atoms = [Atom(a1, 'eq', backend._cats[a1][s // k2]), Atom(a2, 'eq', backend._cats[a2][s % k2])]
            if isinstance(bname, tuple):
                atoms.append(Atom(bname[0], 'ge', repr(bname[1])))
            else:
                atoms.append(Atom(bname, 'eq', backend._cats[bname][v]))
            key = frozenset(atoms)  # the same triple is found once per choice of breakdown
            if key not in seen:
                seen.add(key)
                out.append((tuple(atoms), score))
        return out[:limit]

    return _cached(backend, 'insight_generic', compute)


def subgroup_insights(backend, limit: int = 100, sample: int = 50_000) -> list[Scored]:
    def compute():
        import pysubgroup as ps

        b = backend
        idx = np.sort(np.random.default_rng(0).choice(b.n, size=min(sample, b.n), replace=False))
        ctx_attrs = [a for a in CONTEXT_ATTRIBUTES if a in b.vocab.values]
        df = b.frame.iloc[idx][ctx_attrs].astype(str)
        searchspace = [s for s in ps.create_selectors(df) if isinstance(s, ps.EqualitySelector)
                       and s.attribute_value not in ('nan', 'None')]
        upper = sorted(b.vocab.thresholds.get(TAIL_MEASURE, []))[-3:]
        patterns = [a for a in b.atoms if a.field in STRUCTURAL_ATTRIBUTES + JOIN_ONLY_ATTRIBUTES
                    or (a.field == TAIL_MEASURE and a.op == 'ge' and float(a.term) in upper)]
        found = []
        for p in patterns:
            data = df.copy()
            data['__target'] = np.unpackbits(b.atom_bits(p), count=b.n).astype(bool)[idx]
            task = ps.SubgroupDiscoveryTask(data, ps.BinaryTarget('__target', True), searchspace,
                                            result_set_size=10, depth=2, qf=ps.WRAccQF())
            for quality, sg, *_ in ps.BeamSearch(beam_width=20).execute(task).to_descriptions():
                sels = sg.selectors if hasattr(sg, 'selectors') else [sg]
                if len(sels) != 2 or quality <= 0:
                    continue
                atoms = tuple(Atom(s.attribute_name, 'eq', str(s.attribute_value)) for s in sels) + (p,)
                found.append((atoms, float(quality)))
        found.sort(key=lambda x: (-x[1], str(x[0])))
        return found[:limit]

    return _cached(backend, 'subgroup_beam', compute)


def generic_strength(backend, n: int = 100) -> dict:
    """For the top history-free insights: the pattern atom's deviation in its subspace (the same
    data evidence proposers attach to their refinements). Computed once per database."""
    def compute():
        out = []
        for d, _ in generic_insights(backend)[:n]:
            dev = backend.deviation(tuple(d[:-1]))
            out.append((d, float(dev.get(d[-1], 0.0))))
        return out
    return {d: v for d, v in _cached(backend, 'insight_generic_strength', compute)}


def m_insight_generic(ctx: Context, k: int) -> list[Scored]:
    return _dedupe(generic_insights(ctx.backend), k)


def m_subgroup_beam(ctx: Context, k: int) -> list[Scored]:
    return _dedupe(subgroup_insights(ctx.backend), k)


def _precompute(args) -> str:
    sf, seed, root, plant_kwargs, view, star = args
    from pathlib import Path
    from .backend import Backend
    from .data import build
    from .methods import global_insights
    from .plant import PlantConfig
    b = Backend(Path(build(sf, seed, PlantConfig.for_view(view, **plant_kwargs), root=root, view=view, star=star)))
    global_insights(b)
    generic_insights(b)
    generic_strength(b)
    subgroup_insights(b)
    return str(b.db_dir)


def main(argv=None) -> int:
    """Precompute the history-free miners for several databases in parallel."""
    import argparse
    from concurrent.futures import ProcessPoolExecutor
    from pathlib import Path
    ap = argparse.ArgumentParser(description=main.__doc__)
    ap.add_argument('--sf', type=float, default=1.0)
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--root', type=Path, default=Path('data/tpcds_dest'))
    ap.add_argument('--workers', type=int, default=10)
    ap.add_argument('--structural-gain', type=float)
    ap.add_argument('--tail-fraction', type=float)
    ap.add_argument('--compositional-swap', type=float)
    ap.add_argument('--view', default='narrow')
    ap.add_argument('--star', action='store_true')
    args = ap.parse_args(argv)
    plant_kwargs = {k: v for k, v in (('structural_gain', args.structural_gain), ('tail_fraction', args.tail_fraction),
                                      ('compositional_swap', args.compositional_swap)) if v is not None}
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for d in pool.map(_precompute, [(args.sf, s, args.root, plant_kwargs, args.view, args.star)
                                        for s in args.seeds]):
            print(d)
    return 0


if __name__ == '__main__':
    import sys
    sys.exit(main())
