"""D. Sessions without a goal: absolute false-destination rates and the direction of the
separation AUROC.

Runs 2-4 (gp_eval definitions, recomputed and checked against the published cells.csv):
- false destination: on sessions with no planted target (kind == 'null'), the mean over prefixes
  with observed >= 1 of "a top-5 candidate matches some plant" (Jaccard >= .5), averaged within a
  session and then across sessions. In run 4 a 'null' session that later adopts a goal (alpha
  cells) stays in this set, with all its prefixes.
- separation AUROC: goal_recog's top score (score1), averaged within a session over the window
  (observed >= 1, end - observed >= 2), ranked between sessions with a target (positive class) and
  without (negative class). AUROC = P(score of a goal session > score of a no-goal session), ties
  counted half. AUROC < .5 means the no-goal sessions tend to get the HIGHER top score.

Run 1: null sessions are stored (4 per seed, setting and sharing). The same two measures are
computed per setting (new, not in the published note), and risk_coverage (results note section 5)
is recomputed.

Outputs: D_nogoal_runs234.csv, D_nogoal_run1.csv, D_run1_selective.csv, D.md.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C

ARM = {'shallow-2': 'two to go', 'shallow-1': 'one to go'}


def false_dest(p: pd.DataFrame) -> pd.DataFrame:
    u = p[(p.kind == 'null') & (p.observed >= 1)]
    return u.pivot_table(index='unit', columns='method', values='hitk', aggfunc='mean', observed=True)


def separation(p: pd.DataFrame) -> dict:
    q = C.window(p[p.method == 'goal_recog'])
    u = q.groupby('unit').agg(score=('score1', 'mean'), directed=('kind', lambda k: k.iloc[0] != 'null')).dropna()
    pos, neg = u.score[u.directed].to_numpy(), u.score[~u.directed].to_numpy()
    if len(pos) == 0 or len(neg) == 0:
        return dict(auroc=np.nan, n_goal=len(pos), n_nogoal=len(neg))
    ranks = pd.Series(np.r_[pos, neg]).rank().to_numpy()
    auc = (ranks[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))
    return dict(auroc=float(auc), one_minus_auroc=float(1 - auc), n_goal=len(pos), n_nogoal=len(neg),
                higher_score_class='goal' if auc > 0.5 else ('no goal' if auc < 0.5 else 'tie'),
                median_top_score_goal=float(np.median(pos)), median_top_score_nogoal=float(np.median(neg)))


def stored(cells, measure, method, key):
    q = cells[(cells.measure == measure) & (cells.method == method)]
    for k, v in key.items():
        if k not in cells:
            continue
        q = q[q[k].isna()] if v is None else q[q[k].astype(str) == str(v)]
    assert len(q) == 1, (measure, method, key, len(q))
    return float(q.value.iloc[0]), int(q.n.iloc[0])


def gp_rows(p, run, cells, pooled_shares=False):
    rows = []
    groups = p.groupby(['profile', 'arm', 'rationality', 'dials'], observed=True) if pooled_shares \
        else p.groupby('cell', observed=True)
    for _, g in groups:
        if pooled_shares:
            g = g.assign(unit=g.share.astype(str) + ':' + g.unit.astype(str))
        s0 = g.iloc[0]
        key = dict(profile=s0.profile, arm=s0.arm, share=None if pooled_shares else float(s0.share),
                   rationality=s0.rationality, dials=s0.dials)
        fd = false_dest(g)
        sep = separation(g)
        sess = g.drop_duplicates('unit')
        und = sess[sess.kind == 'null']
        row = dict(run=run, **key, arm_label=ARM[key['arm']], undirected_sessions=len(und),
                   undirected_scored=int(fd['goal_recog'].notna().sum()),
                   false_dest_goal_recog=float(fd['goal_recog'].mean()),
                   false_dest_insight_global=float(fd['insight_global'].mean()),
                   false_dest_diff=float((fd['goal_recog'] - fd['insight_global']).mean()), **sep)
        if 'n_goals' in und and und.n_goals.notna().any():
            row['undirected_that_adopt_a_goal'] = int((und.n_goals > 0).sum())
        for m in ('goal_recog', 'insight_global'):
            v, n = stored(cells, 'false_dest', m, key)
            assert abs(v - row[f'false_dest_{m}']) < 1e-9 and n == row['undirected_scored'], (key, m)
        v, n = stored(cells, 'separation_auc', 'goal_recog', key)
        assert (np.isnan(v) and np.isnan(sep['auroc'])) or abs(v - sep['auroc']) < 1e-9, (key, v, sep)
        assert n == sep['n_goal'] + sep['n_nogoal'], (key, n, sep)
        row['auroc_as_stored'] = v
        rows.append(row)
    return rows


rows = []
p2 = C.load_gp_run(C.RUN2, 'run2')
c2 = pd.read_csv(C.RUN2 / 'analysis/cells.csv')
rows += gp_rows(p2, 2, c2) + gp_rows(p2, 2, c2, pooled_shares=True)
rows += gp_rows(C.load_gp_run(C.RUN3, 'run3'), 3, pd.read_csv(C.RUN3 / 'analysis/cells.csv'))
rows += gp_rows(C.load_gp_run(C.RUN4, 'run4'), 4, pd.read_csv(C.RUN4_ANALYSIS / 'cells.csv'))
out = pd.DataFrame(rows)
out['share'] = out.share.map(lambda v: 'pooled' if v is None or (isinstance(v, float) and np.isnan(v)) else v)
out.to_csv(C.HERE / 'D_nogoal_runs234.csv', index=False)

# ------------------------------------------------------------------ run 1
p = C.load_run1()
r1 = []
for (setting, sharing), g in p.groupby(['setting', 'sharing'], observed=True):
    if setting not in (f'G1 beta={C.BETA_HAT}', 'G2'):
        continue
    fd = false_dest(g)
    sep = separation(g)
    r1.append(dict(setting=setting, sharing=sharing, null_sessions=int(fd['goal_recog'].notna().sum()),
                   false_dest_goal_recog=float(fd['goal_recog'].mean()),
                   false_dest_insight_global=float(fd['insight_global'].mean()),
                   false_dest_insight_generic=float(fd['insight_generic'].mean()), **sep))
r1 = pd.DataFrame(r1)
r1.to_csv(C.HERE / 'D_nogoal_run1.csv', index=False)

# the published pooled null table (summary.md): every prefix (observed = 0 included), all settings and both
# sharings, grouped by (seed, family, beta, sharing, session). beta is NaN for G2 and pandas drops NaN group
# keys, so the published table leaves the G2 null sessions out. Both versions are recomputed here.
null = p[p.kind == 'null']
pub = null.groupby(['seed', 'family', 'beta', 'sharing', 'session', 'method'], observed=True).hitk.mean() \
    .groupby('method', observed=True).mean()
pub_all = null.groupby(['seed', 'setting', 'sharing', 'session', 'method'], observed=True).hitk.mean() \
    .groupby('method', observed=True).mean()
assert round(float(pub['goal_recog']), 3) == 0.273 and round(float(pub['insight_generic']), 3) == 0.900, pub

# risk_coverage (run.py), recomputed, with the null rate under three definitions
pool = p[(p.sharing == 'unique') & (p.kind != 'null') & p.arrived & (p.steps_before >= 2) & (p.observed >= 1)]
nulls = p[(p.sharing == 'unique') & (p.kind == 'null') & (p.observed >= 1)]
stored_rc = pd.read_csv(C.RUN1 / 'risk_coverage.csv').set_index('method')
sel = []
for method in ('goal_recog', 'goal_recog_matched', 'attention_belief', 'insight_generic', 'insight_global'):
    g = pool[pool.method == method].dropna(subset=['score1'])
    order = g.sort_values('score1', ascending=False, kind='stable')
    hits = order.hitk.to_numpy().astype(float)
    cum = np.cumsum(hits) / np.arange(1, len(hits) + 1)
    nm = nulls[nulls.method == method].dropna(subset=['score1'])
    for c in (0.25, 0.5):
        k = max(1, int(round(c * len(hits))))
        thr = order.score1.iloc[k - 1]
        ans = nm.assign(a=nm.score1 >= thr)
        by_sess = ans.groupby(['seed', 'setting', 'session'], observed=True).a
        row = dict(method=method, coverage=c, pool_prefixes=len(g),
                   pool_sessions=int(g.groupby(['seed', 'setting', 'session'], observed=True).ngroups),
                   threshold=float(thr), selective_hit=float(cum[k - 1]),
                   pool_prefixes_at_or_above_threshold=int((g.score1 >= thr).sum()),
                   null_prefixes=len(nm), null_sessions=int(by_sess.ngroups),
                   null_rate_prefix_share=float(ans.a.mean()),  # the code's definition
                   null_rate_sessions_with_any_answer=float(by_sess.any().mean()),
                   null_rate_session_mean_of_prefix_share=float(by_sess.mean().mean()),
                   stored_selective_hit=float(stored_rc.loc[method, f'sel_hit@{int(c * 100)}%']),
                   stored_null_false=float(stored_rc.loc[method, f'null_false@{int(c * 100)}%']))
        assert abs(row['selective_hit'] - row['stored_selective_hit']) < 1e-9, row
        assert abs(row['null_rate_prefix_share'] - row['stored_null_false']) < 1e-9, row
        sel.append(row)
sel = pd.DataFrame(sel)
sel.to_csv(C.HERE / 'D_run1_selective.csv', index=False)

# ------------------------------------------------------------------ markdown
cols = ['arm_label', 'profile', 'share', 'rationality', 'dials', 'undirected_scored', 'false_dest_goal_recog',
        'false_dest_insight_global', 'n_goal', 'n_nogoal', 'auroc', 'one_minus_auroc', 'higher_score_class',
        'median_top_score_goal', 'median_top_score_nogoal', 'undirected_that_adopt_a_goal']
ren = {'arm_label': 'arm', 'undirected_scored': 'no-goal sessions (false dest.)', 'false_dest_goal_recog': 'FD goal_recog',
       'false_dest_insight_global': 'FD insight_global', 'n_goal': 'goal sessions (AUROC)',
       'n_nogoal': 'no-goal sessions (AUROC)', 'auroc': 'AUROC', 'one_minus_auroc': '1 - AUROC',
       'higher_score_class': 'higher top score', 'median_top_score_goal': 'median score, goal',
       'median_top_score_nogoal': 'median score, no goal', 'undirected_that_adopt_a_goal': 'no-goal sessions that adopt'}
drop = {2: ['rationality', 'dials', 'undirected_that_adopt_a_goal'], 3: ['share', 'dials', 'undirected_that_adopt_a_goal'],
        4: ['profile', 'share', 'rationality']}
md = []
for run, name in ((2, 'Run 2 (profiles)'), (3, 'Run 3 (beta)'), (4, 'Run 4 (dials)')):
    g = out[out.run == run].sort_values('arm_label', ascending=False, kind='stable')
    if run == 4:
        g = g.assign(undirected_that_adopt_a_goal=g.undirected_that_adopt_a_goal.fillna(0).astype(int))
    t = g[[c for c in cols if c not in drop[run]]].rename(columns=ren)
    below = int((g.auroc < 0.5).sum())
    md += [f'**{name}**: {below} of {len(g)} rows have AUROC < .5 '
           f'(range {g.auroc.min():.3f} to {g.auroc.max():.3f})\n', C.md_table(t, floatfmt='{:.3f}') + '\n']
md += ['**Run 1 (corner)**, per setting, gp_eval definitions applied to the stored points (not in the published note)\n',
       C.md_table(r1.rename(columns=ren), floatfmt='{:.3f}') + '\n',
       'Published pooled null table (summary.md: all settings and both sharings, every prefix including '
       'observed = 0), recomputed as the code groups it (G2 null sessions dropped, because their beta is NaN): '
       + ', '.join(f'{m} {pub[m]:.3f}' for m in ('goal_recog', 'insight_global', 'insight_generic'))
       + '; with the G2 null sessions included: '
       + ', '.join(f'{m} {pub_all[m]:.3f}' for m in ('goal_recog', 'insight_global', 'insight_generic')) + '\n',
       '**Run 1 selective numbers (results note section 5), recomputed**\n',
       C.md_table(sel[['method', 'coverage', 'pool_prefixes', 'pool_sessions', 'selective_hit', 'null_prefixes',
                       'null_sessions', 'null_rate_prefix_share', 'null_rate_sessions_with_any_answer',
                       'null_rate_session_mean_of_prefix_share']], floatfmt='{:.3f}') + '\n']
(C.HERE / 'D.md').write_text('\n'.join(md))
print('\n'.join(md))
