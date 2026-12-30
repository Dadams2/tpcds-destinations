"""Dev table of every pool_overlap variant (run_variants.sh): hit@5 on the slice, G1 at beta-hat.

    python artifacts/controls-dev1/variants_table.py artifacts/controls-dev1/variants

Slice and statistics as analyze.py. Writes variants_table.csv and variants_table.md into the run.
"""
from pathlib import Path
import sys

import pandas as pd
from scipy.stats import wilcoxon

from tpcds_destinations.run import _prepare

sys.path.insert(0, str(Path(__file__).parent))
from analyze import eligible, md, seed_boot, session_boot  # noqa: E402

run = Path(sys.argv[1])
p = _prepare(pd.read_csv(run / 'points.csv.gz', low_memory=False))
per = eligible(p).groupby(['seed', 'session', 'method']).hitk.mean().unstack('method')
rows = []
for m in per.columns:
    d = per['goal_recog'] - per[m]
    nz = d[d != 0]
    by_seed = per[m].groupby(level='seed').mean()
    lo, hi = session_boot(d) if len(nz) else (0.0, 0.0)
    rows.append(dict(method=m, n=len(per), hit5=per[m].mean(), seed_min=by_seed.min(), seed_max=by_seed.max(),
                     goal_recog_minus=d.mean(), wilcoxon_p=float(wilcoxon(nz).pvalue) if len(nz) else 1.0,
                     session_lo=lo, session_hi=hi, seeds_goal_recog_ahead=int((d.groupby(level='seed').mean() > 0).sum())))
t = pd.DataFrame(rows).sort_values('hit5', ascending=False)
t.to_csv(run / 'variants_table.csv', index=False)
text = md(t, {'wilcoxon_p': '{:.2g}', 'goal_recog_minus': '{:+.3f}', 'session_lo': '{:+.3f}', 'session_hi': '{:+.3f}'})
(run / 'variants_table.md').write_text(text + '\n')
print(text)
