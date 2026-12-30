"""G. Post hoc re-aggregations of the fitted-profile dials run (seeds 220-229,
artifacts/dials-profiles-heldout1; pre-registration search-paper tpcds-dials-profiles-prereg.md).

Nothing is rerun: every number is re-aggregated from the stored per-prefix files. The registered
verdicts (verdicts.py on analysis/cells.csv) stay as published; this is sensitivity analysis.

G1. Seed-level sensitivity of every registered estimate: the gamma 1 unrelated contrast and d
    (H11, H12), d with the dials off, and the sixteen stop-rule contrasts against
    attention_belief (H14, H15). Per-seed values, seeds sharing the pooled sign, and a seed
    bootstrap (analysis_A.emit's statistic: pooled session mean on the resampled seeds).
    Each pooled value is asserted equal to the published one in analysis/cells.csv.
G2. Goal switching in time order (analysis_C's definitions): k = observed actions chosen under
    the scored goal. Share of scored prefixes with k = 0 per switching cell, and hit@5 against
    the active goal by k, split by initial goal / goal adopted by a switch.

Outputs: G_seed_sensitivity.csv, G_per_seed.csv, G_k0_share.csv, G_by_k.csv, G.md.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C

RUN = C.DIALS_WT / 'artifacts/dials-profiles-heldout1'
IG, AB = 'insight_global', 'attention_belief'
METHODS = ['goal_recog', IG, AB]
ARM = {'shallow-2': 'two to go', 'shallow-1': 'one to go'}
SWITCH = ['g0.25U', 'g0.65U', 'g1.0U', 'g0.25R']
STOPS = {'aspiration': 'aspiration:a0=0.8,delta=0.018', 'frustration': 'frustration:k=5', 'mvt': 'mvt:w=3',
         'cutoff': 'cutoff:c=0.325'}
BINS = ['0', '1', '2', '3', '4', '5+']


def load() -> pd.DataFrame:
    f = C.CACHE / 'run5.parquet'
    if f.exists():
        return pd.read_parquet(f)
    from tpcds_destinations.gp_eval import load_cell
    parts = []
    for d in sorted((RUN / 'cells').iterdir()):
        if not (d / 'points.csv.gz').exists():
            continue
        p = load_cell(d)
        p = p[p.method.isin(METHODS)]
        p['cell'] = d.name
        parts.append(C._slim(p))
        print(f'  read {d.name}: {len(p)} rows', flush=True)
    out = pd.concat(parts, ignore_index=True)
    for c in C.CATS:
        if c in out:
            out[c] = out[c].astype('category')
    C.CACHE.mkdir(parents=True, exist_ok=True)
    out.to_parquet(f, index=False)
    return out


p = load()
cells = pd.read_csv(RUN / 'analysis/cells.csv')
seeds = sorted(p.seed.unique())
assert seeds == list(range(220, 230)), seeds
rows, long = [], []


def stored(measure, method, profile, arm, dials):
    q = cells[(cells.measure == measure) & (cells.method == method) & (cells.profile == profile)
              & (cells.arm == arm) & (cells.dials == dials)]
    assert len(q) == 1, (measure, method, profile, arm, dials, len(q))
    r = q.iloc[0]
    return float(r.value), float(r.lo), float(r.hi)


def unit_scores(g: pd.DataFrame) -> pd.DataFrame:
    w = C.window(g).dropna(subset=['hit_active'])
    s = w.pivot_table(index='unit', columns='method', values='hit_active', aggfunc='mean', observed=True)
    s['seed'] = w.drop_duplicates('unit').set_index('unit').seed.reindex(s.index)
    return s


def emit(label, hyp, d: pd.Series, seed: pd.Series, published, ci):
    d = d.dropna()
    seed = seed.reindex(d.index)
    g = d.groupby(seed)
    s = g.sum().reindex(seeds, fill_value=0.0).to_numpy(dtype=float)
    n = g.size().reindex(seeds, fill_value=0).to_numpy(dtype=float)
    idx = np.random.default_rng(C.BOOT_SEED).integers(len(seeds), size=(C.BOOT, len(seeds)))
    with np.errstate(invalid='ignore', divide='ignore'):
        pooled = s.sum() / n.sum()
        vals = s / n
        boots = s[idx].sum(1) / n[idx].sum(1)
    assert abs(pooled - published) < 1e-9, (label, pooled, published)
    lo, hi = np.nanquantile(boots, [0.025, 0.975])
    ok = ~np.isnan(vals)
    same = int((np.sign(vals[ok]) == np.sign(pooled)).sum())
    zero = int((vals[ok] == 0).sum())
    rows.append(dict(estimate=label, rule=hyp, pooled=pooled, n_sessions=int(n.sum()), session_lo=ci[0],
                     session_hi=ci[1], seed_lo=float(lo), seed_hi=float(hi), seeds_defined=int(ok.sum()),
                     seeds_same_sign=same, seeds_opposite_sign=int(ok.sum()) - same - zero, seeds_exactly_zero=zero,
                     seed_min=float(np.nanmin(vals)), seed_max=float(np.nanmax(vals)), n_seed_min=int(n.min()),
                     n_seed_max=int(n.max()), boot_undefined=int(np.isnan(boots).sum())))
    for sd, v, k in zip(seeds, vals, n):
        long.append(dict(estimate=label, seed=sd, n_sessions=int(k), value=v))


# ------------------------------------------------------------------ G1
H = {('esw', 'shallow-2'): 'a', ('esw', 'shallow-1'): 'b', ('sqlshare', 'shallow-2'): 'c',
     ('sqlshare', 'shallow-1'): 'd'}
H15 = {('esw', 'shallow-2', 'frustration'): 'a', ('esw', 'shallow-2', 'mvt'): 'b', ('esw', 'shallow-1', 'mvt'): 'c',
       ('esw', 'shallow-2', 'cutoff'): 'd', ('sqlshare', 'shallow-2', 'aspiration'): 'e',
       ('sqlshare', 'shallow-2', 'cutoff'): 'f'}
for (prof, arm), h in H.items():
    g = p[(p.profile == prof) & (p.arm == arm)]
    sc = {dl: unit_scores(g[g.dials == dl]) for dl in ['off', 'g0.65U', 'g1.0U', *STOPS.values()]}
    name = f'{prof}, {ARM[arm]}'
    for dl, ref, hyp in (('off', IG, ''), ('off', AB, ''), ('g0.65U', IG, ''), ('g1.0U', IG, f'H12{h}')):
        s = sc[dl]
        v, lo, hi = stored('hit_active_diff', f'goal_recog - {ref}', prof, arm, dl)
        emit(f'{name}, {dl}: d = goal_recog - {ref}', hyp, s['goal_recog'] - s[ref], s.seed, v, (lo, hi))
    a, b = sc['off'], sc['g1.0U']
    d = (b['goal_recog'] - b[IG]) - (a['goal_recog'] - a[IG])
    v, lo, hi = stored('dial_contrast', f'goal_recog - {IG}', prof, arm, 'g1.0U')
    emit(f'{name}: contrast gamma 1 unrelated - off, goal_recog - {IG}', f'H11{h}', d, b.seed, v, (lo, hi))
    for rule, dl in STOPS.items():
        b = sc[dl]
        d = (b['goal_recog'] - b[AB]) - (a['goal_recog'] - a[AB])
        v, lo, hi = stored('dial_contrast', f'goal_recog - {AB}', prof, arm, dl)
        hyp = f'H14{h}' + (f', H15{H15[(prof, arm, rule)]}' if (prof, arm, rule) in H15 else '')
        emit(f'{name}: contrast {rule} - off, goal_recog - {AB}', hyp, d, b.seed, v, (lo, hi))
        v, lo, hi = stored('hit_active_diff', f'goal_recog - {AB}', prof, arm, dl)
        emit(f'{name}, {rule}: d = goal_recog - {AB}', '', b['goal_recog'] - b[AB], b.seed, v, (lo, hi))

sens = pd.DataFrame(rows)
sens.to_csv(C.HERE / 'G_seed_sensitivity.csv', index=False)
pd.DataFrame(long).to_csv(C.HERE / 'G_per_seed.csv', index=False)


# ------------------------------------------------------------------ G2
def cluster_boot(hit, n):
    rng = np.random.default_rng(C.BOOT_SEED)
    idx = rng.integers(len(n), size=(C.BOOT, len(n)))
    with np.errstate(invalid='ignore', divide='ignore'):
        v = hit[idx].sum(1) / n[idx].sum(1)
    if np.isnan(v).all():
        return np.nan, np.nan
    lo, hi = np.nanquantile(v, [0.025, 0.975])
    return float(lo), float(hi)


shares, byk = [], []
for (prof, arm), _ in H.items():
    for dl in ['off', *SWITCH]:
        g = p[(p.profile == prof) & (p.arm == arm) & (p.dials == dl)].copy()
        g['goal'] = g.goal.astype(str)
        base = g[(g.method == 'goal_recog') & (g.goal != '')].sort_values(['unit', 'observed']).copy()
        new = (base.goal != base.groupby('unit').goal.shift()).astype(int)
        base['spell'] = new.groupby(base.unit).cumsum()
        base['t0'] = base.groupby(['unit', 'spell'])['observed'].transform('min')
        base['k'] = base.observed - base.t0
        per = base.groupby('unit').agg(changes=('spell', 'max'), n_obs=('observed', 'size'),
                                       last=('observed', 'max'), first=('observed', 'min'),
                                       switches=('n_switches', 'first'))
        assert (per.n_obs == per['last'] + 1).all() and (per['first'] == 0).all(), (prof, arm, dl)
        if dl == 'off':
            assert (per.changes == 1).all(), (prof, arm, dl)
        else:
            assert (per.changes - 1 == per.switches).all(), (prof, arm, dl)
        base['bin'] = np.where(base.k >= 5, '5+', base.k.astype(str))
        base['spell_type'] = np.where(base.spell == 1, 'first goal', 'after a switch')
        w = C.window(g).dropna(subset=['hit_active']).merge(
            base[['unit', 'observed', 'k', 'bin', 'spell', 'spell_type']], on=['unit', 'observed'], how='inner')
        sco = w[w.method == 'goal_recog']
        units = np.sort(sco.unit.unique())
        shares.append(dict(profile=prof, arm=ARM[arm], cell=dl, sessions=len(units), scored_prefixes=len(sco),
                           k0_share=float((sco.k == 0).mean()), k_le_1_share=float((sco.k <= 1).mean()),
                           after_switch_share=float((sco.spell_type == 'after a switch').mean())))
        for st in ('all', 'first goal', 'after a switch'):
            ws = w if st == 'all' else w[w.spell_type == st]
            for b in BINS:
                wb = ws[ws.bin == b]
                sb = wb[wb.method == 'goal_recog']
                if not len(sb):
                    continue
                row = dict(profile=prof, arm=ARM[arm], cell=dl, spell=st, k=b, scored_prefixes=len(sb),
                           sessions=int(sb.unit.nunique()))
                for m in METHODS:
                    row[m] = float(wb[wb.method == m].hit_active.mean())
                hit = sb.groupby('unit').hit_active.sum().reindex(units, fill_value=0.0).to_numpy()
                n = sb.groupby('unit').size().reindex(units, fill_value=0).to_numpy(dtype=float)
                row['goal_recog_lo'], row['goal_recog_hi'] = cluster_boot(hit, n)
                byk.append(row)

sh, bk = pd.DataFrame(shares), pd.DataFrame(byk)
sh.to_csv(C.HERE / 'G_k0_share.csv', index=False)
bk.to_csv(C.HERE / 'G_by_k.csv', index=False)

# ------------------------------------------------------------------ markdown
t = pd.DataFrame({
    'estimate': sens.estimate, 'rule': sens.rule, 'pooled': sens.pooled.map('{:+.3f}'.format), 'n': sens.n_sessions,
    'session 95% CI': [f'[{a:+.3f}, {b:+.3f}]' for a, b in zip(sens.session_lo, sens.session_hi)],
    'seed-bootstrap 95% CI': [f'[{a:+.3f}, {b:+.3f}]' for a, b in zip(sens.seed_lo, sens.seed_hi)],
    'seeds same / opposite / zero': [f'{a} / {b} / {c}' for a, b, c in
                                     zip(sens.seeds_same_sign, sens.seeds_opposite_sign, sens.seeds_exactly_zero)],
    'seed min': sens.seed_min.map('{:+.3f}'.format), 'seed max': sens.seed_max.map('{:+.3f}'.format),
    'sessions per seed': [f'{a}-{b}' for a, b in zip(sens.n_seed_min, sens.n_seed_max)]})
md = ['**G1. Seed-level sensitivity** (pooled values equal analysis/cells.csv; asserted)\n', C.md_table(t) + '\n',
      '**G2. Share of scored prefixes with k = 0**\n', C.md_table(sh, floatfmt='{:.3f}') + '\n',
      '**G2. hit@5 against the active goal by k** (prefix-level means; interval: session-clustered bootstrap)\n']
f = bk[bk.cell.isin(['off', 'g0.25U', 'g0.25R', 'g0.65U'])]
f = f[~((f.cell == 'off') & (f.spell != 'all'))]
md.append(C.md_table(pd.DataFrame({
    'profile': f.profile, 'arm': f.arm, 'cell': f.cell, 'spell': f.spell, 'k': f.k,
    'scored prefixes': f.scored_prefixes, 'sessions': f.sessions,
    'goal_recog [95% CI]': [f'{a:.3f} [{b:.3f}, {c:.3f}]' for a, b, c in
                            zip(f.goal_recog, f.goal_recog_lo, f.goal_recog_hi)],
    IG: f[IG], AB: f[AB]}), floatfmt='{:.3f}') + '\n')
(C.HERE / 'G.md').write_text('\n'.join(md))
print('\n'.join(md))
