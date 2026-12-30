"""Apply the controls' decision rules (search-paper tpcds-controls-prereg.md) to an analysis directory.

    python artifacts/controls-dev1/verdicts.py artifacts/controls-dev1/analysis

Reads pairs.csv (analyze.py) and, for the share rule, the sweep's points next to the analysis
(../sweep/points.csv.gz). A difference rule passes when the mean paired difference meets its
threshold and the two-sided Wilcoxon signed-rank test over sessions gives p < .05. The share rule
(C3) passes when `pool_overlap` recovers half or more of `goal_recog`'s lead over `insight_generic`
(the point estimate) and the 95% session-bootstrap interval of
pool_overlap - (goal_recog + insight_generic) / 2 lies above 0. C8 reads across.csv: the lead of
`goal_recog` over `insight_generic` under GR minus the same lead under G1, paired by plant (the
sessions eligible in both settings); it passes when the difference is at or below its threshold and
the 95% session-bootstrap interval lies below 0. Prints a markdown table.
"""
from pathlib import Path
import sys

import pandas as pd

from tpcds_destinations.run import _prepare

sys.path.insert(0, str(Path(__file__).parent))
from analyze import G1, GR, eligible, seed_boot, session_boot  # noqa: E402

ALPHA = 0.05
# id, setting, a, b, threshold (a - b >= threshold), what it says
RULES = [
    ('C1', G1, 'goal_recog', 'insight_generic', 0.10, 'the headline again, on new seeds (the baselines H1 rule)'),
    ('C2', G1, 'goal_recog', 'pool_overlap', 0.02, 'the likelihood adds to a naive ranking of the same pool'),
    ('C4', G1, 'pool_overlap', 'insight_generic', 0.10, 'the pool with a naive use of the history beats history-free mining'),
    ('C5', GR, 'goal_recog', 'insight_generic', 0.09, 'the lead holds for an analyst the likelihood does not describe'),
    ('C6', GR, 'goal_recog', 'insight_global', 0.09, 'the same, against the miner told the planted roles'),
    ('C7', GR, 'goal_recog', 'pool_overlap', 0.02, 'the likelihood adds to the naive ranking under that analyst too'),
]
SHARE = 0.5  # C3
SHRINK = -0.04  # C8: (lead under GR) - (lead under G1), the same plants


def main(argv=None) -> int:
    analysis = Path((argv or sys.argv[1:])[0])
    pairs = pd.read_csv(analysis / 'pairs.csv').set_index(['setting', 'a', 'b'])
    lines = ['| # | Rule | Result | Verdict |', '|---|---|---|---|']
    for rid, setting, a, b, thr, what in RULES:
        if (setting, a, b) not in pairs.index:
            lines.append(f'| {rid} | {setting}: `{a}` - `{b}` >= {thr:+.2f}, p < .05 ({what}) | missing | **no verdict** |')
            continue
        r = pairs.loc[(setting, a, b)]
        ok = r['diff'] >= thr and r.wilcoxon_p < ALPHA
        lines.append(f'| {rid} | {setting}: `{a}` - `{b}` >= {thr:+.2f}, p < .05 ({what}) | {r.mean_a:.3f} vs {r.mean_b:.3f}, '
                     f'{r["diff"]:+.3f} [{r.session_lo:+.3f}, {r.session_hi:+.3f}], seed-level [{r.seed_lo:+.3f}, '
                     f'{r.seed_hi:+.3f}], p = {r.wilcoxon_p:.2g}, n = {int(r.n)}, seeds +/-: {int(r.seeds_positive)}/'
                     f'{int(r.seeds_negative)} | **{"pass" if ok else "fail"}** |')
    points = analysis.parent / 'sweep' / 'points.csv.gz'
    if points.exists():
        p = _prepare(pd.read_csv(points, low_memory=False))
        per = eligible(p[p.setting == G1]).groupby(['seed', 'session', 'method']).hitk.mean().unstack('method')
        gr, po, ig = per['goal_recog'], per['pool_overlap'], per['insight_generic']
        lead = (gr - ig).mean()
        share = (po - ig).mean() / lead if lead > 0 else float('nan')
        d = (po - SHARE * gr - (1 - SHARE) * ig).dropna()
        lo, hi = session_boot(d)
        slo, shi = seed_boot(d)
        ok = share >= SHARE and lo > 0
        lines.insert(4, f'| C3 | {G1}: `pool_overlap` recovers >= {SHARE:.0%} of the lead of `goal_recog` over '
                     f'`insight_generic`, and the 95% interval of pool_overlap - (goal_recog + insight_generic) / 2 is '
                     f'above 0 | share {share:.2f} ({(po - ig).mean():+.3f} of {lead:+.3f}); {d.mean():+.3f} '
                     f'[{lo:+.3f}, {hi:+.3f}], seed-level [{slo:+.3f}, {shi:+.3f}], n = {len(d)} | '
                     f'**{"pass" if ok else "fail"}** |')
    else:
        lines.insert(4, f'| C3 | share rule | {points} missing | **no verdict** |')
    across = pd.read_csv(analysis / 'across.csv')
    row = across[across.what == 'lead goal_recog - insight_generic: GR - G1']
    if len(row):
        r = row.iloc[0]
        ok = r['diff'] <= SHRINK and r.session_hi < 0
        lines.append(f'| C8 | the lead `goal_recog` - `insight_generic` under GR minus the lead under G1, the same plants: '
                     f'<= {SHRINK:+.2f} with the 95% upper bound < 0 | {r.gr:+.3f} vs {r.g1:+.3f}, {r["diff"]:+.3f} '
                     f'[{r.session_lo:+.3f}, {r.session_hi:+.3f}], seed-level [{r.seed_lo:+.3f}, {r.seed_hi:+.3f}], '
                     f'n = {int(r.n)} | **{"pass" if ok else "fail"}** |')
    else:
        lines.append('| C8 | the lead under GR minus the lead under G1 | missing | **no verdict** |')
    print('\n'.join(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main())
