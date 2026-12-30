"""B. Eligible sessions: how many sessions each cell generated, how many have a goal, how many
contribute at least one eligible prefix (the n behind the hit rates) and how many eligible
prefixes each contributes.

Runs 2-4 (gp_eval): a prefix is eligible when observed >= 1 and end - observed >= 2, with
end = arrival if the session arrived, else its last step (n_steps). Runs 2-3 score directed
sessions (kind != 'null') on hit@5 against the planted target; run 4's primary measure scores
every prefix with an active goal (`hit_active`), so adopting undirected sessions also count.
Run 1 (run.py): unique sessions with a target that ARRIVE, prefixes with observed >= 1 and
steps_before = arrival - observed >= 2.

Outputs: B_eligible_runs234.csv, B_eligible_run1.csv, B.md.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C

ARM = {'shallow-2': 'two to go', 'shallow-1': 'one to go'}


def gp_rows(p: pd.DataFrame, run: int, cells: pd.DataFrame, measure: str) -> list[dict]:
    rows = []
    col = 'hitk' if measure == 'hit' else 'hit_active'
    gr = p[p.method == 'goal_recog']
    for cell, g in gr.groupby('cell', observed=True):
        sess = g.drop_duplicates('unit')
        directed = sess[sess.kind != 'null']
        w = C.window(g)
        w = w[w.kind != 'null'] if col == 'hitk' else w
        w = w.dropna(subset=[col])
        per = w.groupby('unit').size()
        key = dict(profile=sess.profile.iloc[0], arm=sess.arm.iloc[0], share=float(sess.share.iloc[0]),
                   rationality=sess.rationality.iloc[0], dials=sess.dials.iloc[0])
        q = cells[(cells.measure == measure) & (cells.method == 'goal_recog') & (cells.profile == key['profile'])
                  & (cells.arm == key['arm']) & (cells.share == key['share'])]
        if 'rationality' in cells:
            q = q[q.rationality.astype(str) == key['rationality']]
        if 'dials' in cells:
            q = q[q.dials == key['dials']]
        assert len(q) == 1 and int(q.n.iloc[0]) == len(per), (cell, len(q), len(per))
        with_goal = int((sess.n_goals > 0).sum()) if 'n_goals' in sess and sess.n_goals.notna().any() \
            else len(directed)
        rows.append(dict(run=run, cell=cell, **key, arm_label=ARM[key['arm']], sessions=len(sess),
                         directed=len(directed), undirected=len(sess) - len(directed),
                         with_goal_ever=with_goal, directed_arrived=int(directed.arrived.sum()),
                         measure=measure, n_contributing=len(per),
                         contributing_undirected=int((sess.set_index('unit').kind.reindex(per.index) == 'null').sum()),
                         eligible_prefixes=int(per.sum()), eligible_per_session_mean=float(per.mean()),
                         eligible_per_session_median=float(per.median()),
                         sessions_with_one_eligible_prefix=int((per == 1).sum()),
                         n_in_published_cells_csv=int(q.n.iloc[0])))
    return rows


rows = []
rows += gp_rows(C.load_gp_run(C.RUN2, 'run2'), 2, pd.read_csv(C.RUN2 / 'analysis/cells.csv'), 'hit')
rows += gp_rows(C.load_gp_run(C.RUN3, 'run3'), 3, pd.read_csv(C.RUN3 / 'analysis/cells.csv'), 'hit')
rows += gp_rows(C.load_gp_run(C.RUN4, 'run4'), 4, pd.read_csv(C.RUN4_ANALYSIS / 'cells.csv'), 'hit_active')
out = pd.DataFrame(rows)
out.to_csv(C.HERE / 'B_eligible_runs234.csv', index=False)

# run 2 pooled over shares (the n of the note's headline rows)
pooled = out[out.run == 2].groupby(['profile', 'arm_label'], sort=False).agg(
    sessions=('sessions', 'sum'), directed=('directed', 'sum'), directed_arrived=('directed_arrived', 'sum'),
    n_contributing=('n_contributing', 'sum'), eligible_prefixes=('eligible_prefixes', 'sum')).reset_index()
pooled['eligible_per_session_mean'] = pooled.eligible_prefixes / pooled.n_contributing
pooled.to_csv(C.HERE / 'B_eligible_run2_pooled.csv', index=False)

# ------------------------------------------------------------------ run 1
p = C.load_run1()
gr = p[p.method == 'goal_recog']
r1 = []
for (setting, sharing), g in gr.groupby(['setting', 'sharing'], observed=True):
    if setting not in (f'G1 beta={C.BETA_HAT}', 'G2'):
        continue
    sess = g.drop_duplicates(['seed', 'session'])
    goal = sess[sess.kind != 'null']
    arr = goal[goal.arrived]
    e = g[(g.kind != 'null') & g.arrived & (g.steps_before >= 2) & (g.observed >= 1)]
    per = e.groupby(['seed', 'session']).size()
    # goal sessions that never arrive: what the gp_eval window would add (not used by run 1's rule)
    na = g[(g.kind != 'null') & ~g.arrived & (g.observed >= 1) & (g.n_steps - g.observed >= 2)]
    r1.append(dict(setting=setting, sharing=sharing, sessions=len(sess), with_goal=len(goal),
                   null_sessions=len(sess) - len(goal), arrived=len(arr),
                   never_arrive=len(goal) - len(arr),
                   arrived_at_step_1=int((arr.arrival == 1).sum()), arrived_at_step_2=int((arr.arrival == 2).sum()),
                   arrived_at_step_3_or_later=int((arr.arrival >= 3).sum()),
                   n_contributing=len(per), eligible_prefixes=int(per.sum()),
                   eligible_per_session_mean=float(per.mean()), eligible_per_session_median=float(per.median()),
                   arrival_step_median=float(arr.arrival.median()),
                   never_arrive_with_window_prefix=int(na.groupby(['seed', 'session']).ngroups)))
r1 = pd.DataFrame(r1)
r1.to_csv(C.HERE / 'B_eligible_run1.csv', index=False)

# ------------------------------------------------------------------ markdown
md = ['**Run 1** (corner; 28 sessions per seed, setting and sharing: 24 with a target, 4 without)\n',
      C.md_table(r1[['setting', 'sharing', 'sessions', 'with_goal', 'arrived', 'never_arrive', 'arrived_at_step_1',
                     'arrived_at_step_2', 'n_contributing', 'eligible_per_session_mean']],
                 floatfmt='{:.2f}') + '\n',
      '**Run 2** (profiles), shares pooled\n',
      C.md_table(pooled, floatfmt='{:.2f}') + '\n']
for run, name in ((2, 'Run 2 (profiles), per cell'), (3, 'Run 3 (beta), per cell'), (4, 'Run 4 (dials), per cell')):
    g = out[out.run == run]
    cols = ['arm_label', 'profile', 'share', 'rationality', 'dials', 'sessions', 'directed', 'with_goal_ever',
            'directed_arrived', 'n_contributing', 'contributing_undirected', 'eligible_per_session_mean',
            'eligible_per_session_median']
    drop = {2: ['rationality', 'dials', 'with_goal_ever', 'contributing_undirected'],
            3: ['share', 'dials', 'with_goal_ever', 'contributing_undirected'], 4: ['profile', 'share', 'rationality']}[run]
    t = g[[c for c in cols if c not in drop]].sort_values(['arm_label'], ascending=False, kind='stable')
    md += [f'**{name}** (n_contributing is the n of `{g.measure.iloc[0]}` in the published cells.csv)\n',
           C.md_table(t, floatfmt='{:.2f}') + '\n']
(C.HERE / 'B.md').write_text('\n'.join(md))
print('\n'.join(md))
