"""A. Per-seed sensitivity of each headline paired difference, and a seed-level bootstrap.

For every estimate: the ten per-seed values (mean over that seed's eligible sessions), the
eligible sessions per seed, how many seeds share the pooled estimate's sign (and how many have the
opposite sign or are exactly zero), min and max, and
a seed-level bootstrap 95% interval (resample the ten seeds with replacement, 2,000 resamples,
seed 0; statistic = the pooled session mean recomputed on the resampled seeds) next to the
session-bootstrap interval. Sensitivity analysis only: the registered analysis stays as published.

Outputs: A_seed_sensitivity.csv (one row per estimate), A_per_seed.csv (long), A.md.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C

REF = {'shallow-2': 'insight_global', 'shallow-1': 'attention_belief'}
ARM = {'shallow-2': 'two to go', 'shallow-1': 'one to go'}
rows, long = [], []


def unit_scores(p: pd.DataFrame, col: str) -> pd.DataFrame:
    """unit x method mean of `col` over the gp_eval window, with the unit's seed."""
    w = C.window(p)
    if col == 'hitk':
        w = w[w.kind != 'null']
    w = w.dropna(subset=[col])
    s = w.pivot_table(index='unit', columns='method', values=col, aggfunc='mean', observed=True)
    s['seed'] = w.drop_duplicates('unit').set_index('unit').seed.reindex(s.index)
    return s


def per_seed(d: pd.Series, seed: pd.Series, seeds: list) -> tuple[np.ndarray, np.ndarray]:
    """Per-seed sum and count of a per-session difference."""
    ok = d.notna()
    g = d[ok].groupby(seed[ok])
    return (g.sum().reindex(seeds, fill_value=0.0).to_numpy(dtype=float),
            g.size().reindex(seeds, fill_value=0).to_numpy(dtype=float))


def boot_idx(n: int) -> np.ndarray:
    return np.random.default_rng(C.BOOT_SEED).integers(n, size=(C.BOOT, n))


def emit(run, label, seeds, parts, session_ci, ci_source, published=None, n_note=''):
    """parts: list of (sign, sums, ns): the statistic is sum_k sign_k * (sum of sums_k / sum of ns_k).
    One part = a pooled session mean; two parts with signs +1, -1 = a contrast between two cells that
    hold different sessions (run 3), seeds resampled jointly."""
    idx = boot_idx(len(seeds))
    with np.errstate(invalid='ignore', divide='ignore'):
        pooled = sum(sg * s.sum() / n.sum() for sg, s, n in parts)
        seedvals = sum(sg * s / n for sg, s, n in parts)  # NaN where a seed has no eligible session
        boots = sum(sg * s[idx].sum(1) / n[idx].sum(1) for sg, s, n in parts)
    lo, hi = np.nanquantile(boots, [0.025, 0.975])
    ns = sum(n for _, _, n in parts)
    defined = ~np.isnan(seedvals)
    same = int((np.sign(seedvals[defined]) == np.sign(pooled)).sum())
    zero = int((seedvals[defined] == 0).sum())
    opposite = int(defined.sum()) - same - zero
    row = dict(run=run, estimate=label, pooled=pooled, n_sessions=int(ns.sum()), n_note=n_note,
               session_lo=session_ci[0], session_hi=session_ci[1], session_ci_source=ci_source,
               seed_lo=float(lo), seed_hi=float(hi), seeds_defined=int(defined.sum()), seeds_same_sign=same,
               seeds_opposite_sign=opposite, seeds_exactly_zero=zero,
               seed_min=float(np.nanmin(seedvals)), seed_max=float(np.nanmax(seedvals)),
               n_seed_min=int(ns.min()), n_seed_max=int(ns.max()),
               published_value=published, boot_undefined=int(np.isnan(boots).sum()))
    rows.append(row)
    for s, v, n in zip(seeds, seedvals, ns):
        long.append(dict(run=run, estimate=label, seed=s, n_sessions=int(n), value=v))
    if published is not None:
        assert abs(pooled - published) < 1e-9, (label, pooled, published)


def stored(cells: pd.DataFrame, measure: str, method: str, **key) -> tuple[float, float, float]:
    q = cells[(cells.measure == measure) & (cells.method == method)]
    for k, v in key.items():
        q = q[q[k].isna()] if v is None else q[q[k].astype(str) == str(v)]
    assert len(q) == 1, (measure, method, key, len(q))
    r = q.iloc[0]
    return float(r.value), float(r.lo), float(r.hi)


# ------------------------------------------------------------------ run 1 (corner; H1 slice)
p = C.load_run1()
q = p[(p.sharing == 'unique') & (p.family == 'G1') & (p.beta == C.BETA_HAT) & p.arrived & (p.steps_before >= 2)
      & (p.observed >= 1)]
per = q.groupby(['seed', 'session', 'method'], observed=True).hitk.mean().unstack().reset_index()
seeds = sorted(p.seed.unique())
for ref in ('insight_generic', 'insight_global'):
    d = per['goal_recog'] - per[ref]
    s, n = per_seed(d, per.seed, seeds)
    emit(1, f'G1 at beta-hat, H1 slice: goal_recog - {ref}', seeds, [(1, s, n)], C.session_boot(d.to_numpy()),
         'computed here (published test is a Wilcoxon signed-rank, no interval)')

# ------------------------------------------------------------------ run 2 (profiles; shares pooled)
p2 = C.load_gp_run(C.RUN2, 'run2')
cells2 = pd.read_csv(C.RUN2 / 'analysis/cells.csv')
seeds = sorted(p2.seed.unique())
for arm in ('shallow-2', 'shallow-1'):
    for prof in ('esw', 'sqlshare', 'rda', 'react_ida', 'trivago'):
        g = p2[(p2.profile == prof) & (p2.arm == arm)]
        g = g.assign(unit=g.share.astype(str) + ':' + g.unit.astype(str))  # as gp_eval pools shares
        s = unit_scores(g, 'hitk')
        d = s['goal_recog'] - s[REF[arm]]
        v, lo, hi = stored(cells2, 'hit_diff', f'goal_recog - {REF[arm]}', profile=prof, arm=arm, share=None)
        sm, n = per_seed(d, s.seed, seeds)
        emit(2, f'{prof}, {ARM[arm]}, shares pooled: goal_recog - {REF[arm]}', seeds, [(1, sm, n)], (lo, hi),
             'published (cells.csv)', v)

# ------------------------------------------------------------------ run 3 (beta; two to go)
p3 = C.load_gp_run(C.RUN3, 'run3')
cells3 = pd.read_csv(C.RUN3 / 'analysis/cells.csv')
seeds = sorted(p3.seed.unique())
for prof in ('esw', 'sqlshare', 'rda', 'react_ida', 'trivago'):
    parts = {}
    for b in ('0.0', 'inf'):
        g = p3[(p3.profile == prof) & (p3.arm == 'shallow-2') & (p3.rationality == b)]
        s = unit_scores(g, 'hitk')
        d = s['goal_recog'] - s['insight_global']
        parts[b] = per_seed(d, s.seed, seeds)
        v, lo, hi = stored(cells3, 'hit_diff', 'goal_recog - insight_global', profile=prof, arm='shallow-2',
                           rationality=b)
        emit(3, f'{prof}, two to go, beta={b}: goal_recog - insight_global', seeds, [(1, *parts[b])], (lo, hi),
             'published (cells.csv)', v)
    v, lo, hi = stored(cells3, 'beta_contrast', 'goal_recog - insight_global', profile=prof, arm='shallow-2')
    emit(3, f'{prof}, two to go, beta contrast (inf - 0): goal_recog - insight_global', seeds,
         [(1, *parts['inf']), (-1, *parts['0.0'])], (lo, hi),
         'published (cells.csv; sessions resampled within each cell independently)', v,
         n_note='sessions at beta=inf plus beta=0 (the published n also counts beta=1 and 3.87)')

# ------------------------------------------------------------------ run 4 (dials)
p4 = C.load_gp_run(C.RUN4, 'run4')
cells4 = pd.read_csv(C.RUN4_ANALYSIS / 'cells.csv')
seeds = sorted(p4.seed.unique())
for arm in ('shallow-2', 'shallow-1'):
    sc = {}
    for dial in ('off', 'g1.0U'):
        g = p4[(p4.arm == arm) & (p4.dials == dial)]
        s = unit_scores(g, 'hit_active')
        sc[dial] = s
        d = s['goal_recog'] - s['insight_global']
        v, lo, hi = stored(cells4, 'hit_active_diff', 'goal_recog - insight_global', arm=arm, dials=dial)
        sm, n = per_seed(d, s.seed, seeds)
        name = 'off' if dial == 'off' else 'gamma 1 unrelated'
        emit(4, f'{ARM[arm]}, {name}: d = goal_recog - insight_global (hit_active)', seeds, [(1, sm, n)], (lo, hi),
             'published (cells.csv)', v)
    a, b = sc['off'], sc['g1.0U']
    d = ((b['goal_recog'] - b['insight_global']) - (a['goal_recog'] - a['insight_global'])).dropna()
    v, lo, hi = stored(cells4, 'dial_contrast', 'goal_recog - insight_global', arm=arm, dials='g1.0U')
    sm, n = per_seed(d, b.seed.reindex(d.index), seeds)
    emit(4, f'{ARM[arm]}, dial contrast (gamma 1 unrelated - off), paired by session', seeds, [(1, sm, n)],
         (lo, hi), 'published (cells.csv)', v)

out = pd.DataFrame(rows)
out.to_csv(C.HERE / 'A_seed_sensitivity.csv', index=False)
lg = pd.DataFrame(long)
lg.to_csv(C.HERE / 'A_per_seed.csv', index=False)

# ------------------------------------------------------------------ markdown
md = []
for run, g in out.groupby('run'):
    md.append(f'**Run {run}**\n')
    t = pd.DataFrame({
        'estimate': g.estimate,
        'pooled': g.pooled.map('{:+.3f}'.format),
        'n': g.n_sessions,
        'session 95% CI': [f'[{a:+.3f}, {b:+.3f}]' for a, b in zip(g.session_lo, g.session_hi)],
        'seed-bootstrap 95% CI': [f'[{a:+.3f}, {b:+.3f}]' for a, b in zip(g.seed_lo, g.seed_hi)],
        'seeds same / opposite / zero': [f'{a} / {b} / {c}' for a, b, c in
                                         zip(g.seeds_same_sign, g.seeds_opposite_sign, g.seeds_exactly_zero)],
        'seed min': g.seed_min.map('{:+.3f}'.format), 'seed max': g.seed_max.map('{:+.3f}'.format),
        'sessions per seed': [f'{a}-{b}' for a, b in zip(g.n_seed_min, g.n_seed_max)]})
    md.append(C.md_table(t) + '\n')
    w = lg[lg.run == run].assign(cell=lambda x: [('' if np.isnan(v) else f'{v:+.3f}') + f' ({n})'
                                                 for v, n in zip(x.value, x.n_sessions)])
    w = w.pivot(index='estimate', columns='seed', values='cell').reindex(g.estimate).reset_index()
    md.append('Per-seed value (eligible sessions):\n')
    md.append(C.md_table(w) + '\n')
(C.HERE / 'A.md').write_text('\n'.join(md))
print('\n'.join(md))
