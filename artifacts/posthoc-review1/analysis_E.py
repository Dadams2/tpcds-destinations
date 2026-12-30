"""E. Cost, as stored. Nothing is timed here.

Every run stores, per prefix and method, `seconds` (wall-clock of the method call,
time.perf_counter around METHODS[name](ctx, 5) in run.run_session), `queries` (backend queries
issued during the call), `n_cands` (candidates returned, at most 5) and `timeout`. Runs 2-4 also
store `ll_evals` (likelihood evaluations) and, for goal_recog, `pool_size` (the size of the
candidate-goal pool it ranked). Run 1 does not store `pool_size` or `ll_evals`.

The timings were taken inside worker processes of the sweep (63 workers in run 1, 48 in runs 2-3,
4 cells x 12 workers in run 4; three run-4 cells were rerun later), so they are wall-clock under
that load, not isolated measurements.

Offline mining (global_insights, generic_insights, subgroup_insights: once per database, cached
next to it as JSON before the sweep starts) is NOT timed or logged anywhere in the stored files.
The per-prefix `seconds` of the miners is therefore the cost of reading the cached list, and
goal_recog's `seconds` excludes the mining of the generic-insight list it draws candidates from.

Outputs: E_cost.csv, E.md.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C


def cost(p: pd.DataFrame, run: str) -> list[dict]:
    rows = []
    for m, g in p.groupby('method', observed=True):
        s = g.seconds.to_numpy(dtype=float)
        row = dict(run=run, method=m, prefixes=len(g), seconds_mean=float(np.nanmean(s)),
                   seconds_median=float(np.nanmedian(s)), seconds_p95=float(np.nanquantile(s, 0.95)),
                   seconds_max=float(np.nanmax(s)), timeouts=int(g.timeout.astype(str).str.lower().eq('true').sum()),
                   queries_mean=float(g.queries.mean()), candidates_returned_mean=float(g.n_cands.mean()))
        if 'pool_size' in g and g.pool_size.notna().any():
            ps = g.pool_size.dropna().to_numpy(dtype=float)
            row.update(pool_size_mean=float(ps.mean()), pool_size_median=float(np.median(ps)),
                       pool_size_p95=float(np.quantile(ps, 0.95)), pool_size_max=float(ps.max()),
                       pool_size_prefixes=len(ps))
        if 'll_evals' in g and g.ll_evals.notna().any():
            row.update(ll_evals_mean=float(g.ll_evals.mean()), ll_evals_p95=float(g.ll_evals.quantile(0.95)))
        rows.append(row)
    return rows


rows = cost(C.load_run1(), '1 corner (all settings, both sharings)')
for run, name, label in ((C.RUN2, 'run2', '2 profiles'), (C.RUN3, 'run3', '3 beta'), (C.RUN4, 'run4', '4 dials')):
    rows += cost(C.load_gp_run(run, name), label + ' (all cells)')
out = pd.DataFrame(rows)
out.to_csv(C.HERE / 'E_cost.csv', index=False)

keep = ['goal_recog', 'goal_recog_matched', 'insight_global', 'insight_generic', 'attention_belief', 'insight_context',
        'predicate_relax', 'current', 'random', 'subgroup_beam', 'aide_tree', 'dsm_box', 'markov', 'gru', 'transformer',
        'crowd', 'implicit_labels']
t = out[out.method.isin(keep)].copy()
t['method'] = pd.Categorical(t.method, keep, ordered=True)
t = t.sort_values(['run', 'method'], kind='stable')
fm = {'seconds_mean': '{:.4f}', 'seconds_median': '{:.4f}', 'seconds_p95': '{:.4f}', 'seconds_max': '{:.2f}',
      'queries_mean': '{:.2f}', 'candidates_returned_mean': '{:.2f}', 'pool_size_mean': '{:.0f}',
      'pool_size_p95': '{:.0f}', 'pool_size_max': '{:.0f}', 'll_evals_mean': '{:.0f}'}
md = [C.md_table(t[['run', 'method', 'prefixes', 'seconds_mean', 'seconds_median', 'seconds_p95', 'seconds_max',
                    'timeouts', 'queries_mean', 'candidates_returned_mean', 'pool_size_mean', 'pool_size_p95',
                    'pool_size_max', 'll_evals_mean']], formats=fm) + '\n']
(C.HERE / 'E.md').write_text('\n'.join(md))
print('\n'.join(md))
