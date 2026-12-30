"""F. Sensitivity of the headline hit@5 differences to the match threshold (post hoc, 2026-12-21).

A proposal matches a goal when the Jaccard overlap of their rows is at least 0.5 (run.HIT). The points
files store, per prefix and method, `jk`: the best Jaccard among the method's top five proposals against
the session's assigned goal (hitk == (jk >= 0.5) in every file, asserted below). This script re-scores
runs 1-3 at thresholds 0.3, 0.5 and 0.7 from the stored values. Nothing is rerun. Run 4's switching
cells are not covered: the Jaccard against the active goal is not stored per prefix.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from common import RUN1, RUN2, RUN3, HERE, BOOT, BOOT_SEED

TS = (0.3, 0.5, 0.7)
COLS = ['seed', 'session', 'kind', 'arrived', 'arrival', 'n_steps', 'observed', 'method', 'group', 'jk', 'hitk']
METHODS = ['goal_recog', 'insight_global', 'insight_generic', 'attention_belief']


def boot(x):
    x = np.asarray(x, float); rng = np.random.default_rng(BOOT_SEED)
    b = x[rng.integers(len(x), size=(BOOT, len(x)))].mean(1)
    return x.mean(), *np.quantile(b, [.025, .975])


def read(f, extra=()):
    p = pd.read_csv(f, usecols=lambda c: c in COLS + list(extra), keep_default_na=False, na_values=[''], low_memory=False)
    p = p[(p.group == 'search') & p.method.isin(METHODS)].copy()
    for c in ('arrived', 'hitk'):
        p[c] = p[c].astype(str).str.lower().eq('true')
    assert (p.hitk == (p.jk >= 0.5)).all(), f
    return p


def gp_scores(p, t):  # gp_eval.directed_scores with the threshold t
    d = p[p.kind != 'null']
    end = np.where(d.arrived, d.arrival, d.n_steps)
    d = d[(d.observed >= 1) & (end - d.observed >= 2)]
    return d.assign(h=(d.jk >= t).astype(float), unit=d.seed.astype(str) + ':' + d.session.astype(str)) \
            .pivot_table(index='unit', columns='method', values='h', aggfunc='mean')

rows = []
# run 1: G1 at beta-hat, unique, arrived, >= 1 observed, >= 2 steps before arrival
p = read(RUN1 / 'points.csv.gz', extra=['family', 'beta', 'sharing', 'steps_before'])
q = p[(p.family == 'G1') & (p.beta.astype(float).round(2) == 3.87) & (p.sharing == 'unique') & p.arrived
      & (p.observed >= 1) & (p.steps_before >= 2)]
for t in TS:
    s = q.assign(h=(q.jk >= t).astype(float)).pivot_table(index=['seed', 'session'], columns='method', values='h', aggfunc='mean')
    for ref in ('insight_generic', 'insight_global'):
        m, lo, hi = boot(s.goal_recog - s[ref])
        rows.append(dict(run=1, cell='G1 beta-hat, whole', threshold=t, contrast=f'goal_recog - {ref}', n=len(s),
                         goal_recog=s.goal_recog.mean(), ref=s[ref].mean(), diff=m, lo=lo, hi=hi))
# run 2: profiles, shares pooled; two to go vs insight_global, one to go vs attention_belief
cells = {}
for d in sorted((RUN2 / 'cells').iterdir()):
    if (d / 'points.csv.gz').exists():
        c = json.loads((d / 'config.json').read_text())
        cells.setdefault((c['process_profile'], c['process_arm']), []).append(read(d / 'points.csv.gz').assign(cell=d.name))
for (prof, arm), ps in sorted(cells.items()):
    ref = 'insight_global' if arm == 'shallow-2' else 'attention_belief'
    for t in TS:
        s = pd.concat([gp_scores(x, t) for x in ps])
        dd = (s.goal_recog - s[ref]).dropna(); m, lo, hi = boot(dd)
        rows.append(dict(run=2, cell=f'{prof} {arm}', threshold=t, contrast=f'goal_recog - {ref}', n=len(dd),
                         goal_recog=s.goal_recog.mean(), ref=s[ref].mean(), diff=m, lo=lo, hi=hi))
# run 3: two to go, lead over insight_global at beta 0 and infinity, and the change
by = {}
for d in sorted((RUN3 / 'cells').iterdir()):
    if (d / 'points.csv.gz').exists():
        c = json.loads((d / 'config.json').read_text())
        r = c.get('process_rationality')
        if c['process_arm'] == 'shallow-2' and r in (0, 0.0, 'inf', float('inf'), '0', '0.0'):
            by[(c['process_profile'], 'inf' if str(r) == 'inf' or r == float('inf') else '0')] = read(d / 'points.csv.gz')
for prof in sorted({k[0] for k in by}):
    for t in TS:
        ds = {}
        for b in ('0', 'inf'):
            s = gp_scores(by[(prof, b)], t); ds[b] = (s.goal_recog - s.insight_global).dropna().to_numpy()
            m, lo, hi = boot(ds[b])
            rows.append(dict(run=3, cell=f'{prof} two to go, beta {b}', threshold=t, contrast='goal_recog - insight_global',
                             n=len(ds[b]), goal_recog=s.goal_recog.mean(), ref=s.insight_global.mean(), diff=m, lo=lo, hi=hi))
        rng = np.random.default_rng(BOOT_SEED)
        bb = [x[rng.integers(len(x), size=(BOOT, len(x)))].mean(1) for x in (ds['0'], ds['inf'])]
        lo, hi = np.quantile(bb[1] - bb[0], [.025, .975])
        rows.append(dict(run=3, cell=f'{prof} two to go, contrast', threshold=t, contrast='lead(inf) - lead(0)',
                         n=len(ds['0']) + len(ds['inf']), goal_recog=np.nan, ref=np.nan, diff=ds['inf'].mean() - ds['0'].mean(), lo=lo, hi=hi))
out = pd.DataFrame(rows)
out.to_csv(HERE / 'F_threshold_sensitivity.csv', index=False)
pd.set_option('display.width', 220); pd.set_option('display.max_rows', 400)
print(out.round(3).to_string(index=False))
