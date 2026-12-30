"""Reproduction checks: one published number per run, recomputed from the stored per-prefix
files with this directory's own aggregation, before any new table is made."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

import common as C

rows = []


def check(run, what, published, got, places):
    ok = all(round(float(g), pl) == float(p) for g, p, pl in zip(got, published, places))
    rows.append(dict(run=run, quantity=what, published=' / '.join(str(p) for p in published),
                     recomputed=' / '.join(f'{g:.4f}' if isinstance(g, float) else str(g) for g in got),
                     match='yes' if ok else 'NO'))


# ---- run 1: H1 slice (unique, G1 at beta-hat, arrived, >= 2 steps before arrival, >= 1 observed)
p = C.load_run1()
q = p[(p.sharing == 'unique') & (p.family == 'G1') & (p.beta == C.BETA_HAT) & p.arrived & (p.steps_before >= 2)
      & (p.observed >= 1)]
per = q.groupby(['seed', 'session', 'method'], observed=True).hitk.mean().unstack()
d = per['goal_recog'] - per['insight_generic']
pv = float(wilcoxon(d[d != 0]).pvalue)
check(1, 'H1: goal_recog / insight_generic / insight_global hit@5; n sessions',
      [0.39, 0.10, 0.13, 229],
      [float(per.goal_recog.mean()), float(per.insight_generic.mean()), float(per.insight_global.mean()), len(per)],
      [2, 2, 2, 0])
check(1, 'H1: goal_recog - insight_generic (the note prints +0.29, the difference of the two rounded means)',
      [0.29], [float(d.mean())], [2])
rows.append(dict(run=1, quantity='H1: Wilcoxon p (published "p ~ 2e-17")', published='2e-17',
                 recomputed=f'{pv:.3g}', match='yes' if f'{pv:.0e}' == '2e-17' else 'NO'))


# ---- runs 2-4: own aggregation, then compared with the note and with the stored cells.csv
def scores(p, col):
    """unit x method mean of `col` over the gp_eval window (directed sessions for hitk)."""
    w = C.window(p)
    if col == 'hitk':
        w = w[w.kind != 'null']
    w = w.dropna(subset=[col])
    return w.pivot_table(index='unit', columns='method', values=col, aggfunc='mean', observed=True)


p2 = C.load_gp_run(C.RUN2, 'run2')
g = p2[(p2.profile == 'esw') & (p2.arm == 'shallow-2')]
g = g.assign(unit=g.share.astype(str) + ':' + g.unit)
s = scores(g, 'hitk')
d = (s['goal_recog'] - s['insight_global']).dropna().to_numpy()
lo, hi = C.session_boot(d)
check(2, 'H1a ESW two to go, GR - IG, shares pooled: value, lo, hi, n', [0.125, 0.099, 0.151, 889],
      [float(d.mean()), lo, hi, len(d)], [3, 3, 3, 0])

p3 = C.load_gp_run(C.RUN3, 'run3')
g = p3[(p3.profile == 'esw') & (p3.arm == 'shallow-2') & (p3.rationality != 'label')]
diffs = {}
for b, c in g.groupby('rationality', observed=True):
    s = scores(c, 'hitk')
    diffs[float(b)] = (s['goal_recog'] - s['insight_global']).dropna().to_numpy()
betas = sorted(diffs)
rng = np.random.default_rng(C.BOOT_SEED)  # gp_eval.trend_rows: one generator, cells in beta order
boot = np.stack([diffs[b][rng.integers(len(diffs[b]), size=(C.BOOT, len(diffs[b])))].mean(1) for b in betas], 1)
est = diffs[betas[-1]].mean() - diffs[betas[0]].mean()
lo, hi = np.quantile(boot[:, -1] - boot[:, 0], [0.025, 0.975])
check(3, 'H5a ESW two to go beta_contrast (inf - 0), GR - IG: value, lo, hi, n (sessions over the four betas)',
      [0.562, 0.503, 0.623, 1176], [float(est), float(lo), float(hi), int(sum(len(x) for x in diffs.values()))],
      [3, 3, 3, 0])

p4 = C.load_gp_run(C.RUN4, 'run4')
g = p4[p4.arm == 'shallow-2']
a = scores(g[g.dials == 'off'], 'hit_active')
b = scores(g[g.dials == 'g1.0U'], 'hit_active')
d = ((b['goal_recog'] - b['insight_global']) - (a['goal_recog'] - a['insight_global'])).dropna().to_numpy()
lo, hi = C.session_boot(d)
check(4, 'H7a two to go dial_contrast gamma 1 U, GR - IG: value, lo, hi, n', [-0.280, -0.327, -0.232, 307],
      [float(d.mean()), lo, hi, len(d)], [3, 3, 3, 0])

out = pd.DataFrame(rows)
out.to_csv(C.HERE / 'reproduction.csv', index=False)
print(out.to_string(index=False))
