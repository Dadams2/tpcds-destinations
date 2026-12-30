"""SMC against goal recognition: the pre-registered comparisons (tpcds-smc-prereg.md).

    python -m tpcds_destinations.smc_report artifacts/<run>

Reads a run's points, and prints, for G1 at beta-hat and for G2 (unique and
shared sessions, >= 2 steps before arrival), session-averaged hit@5 per method
with a paired Wilcoxon test against `goal_recog`, likelihood evaluations per
call, and the null false-destination rate at 50% coverage.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from .run import risk_coverage

REF = 'goal_recog'


def _load(run: Path) -> pd.DataFrame:
    p = pd.read_csv(run / 'points.csv.gz', low_memory=False)
    return p.assign(kind=p.kind.fillna('null'))


def compare(p: pd.DataFrame, family: str, beta: float | None, methods: list[str]) -> pd.DataFrame:
    q = p[(p.group == 'search') & (p.kind != 'null') & p.arrived & (p.steps_before >= 2)
          & (p.observed >= 1) & (p.family == family)]
    if beta is not None:
        q = q[np.isclose(q.beta.astype(float), beta)]
    keys = ['seed', 'sharing', 'session']
    per = q.assign(hitk=q.hitk.astype(float)).groupby(keys + ['method']).hitk.mean().unstack()
    rows = []
    for m in methods:
        if m not in per:
            continue
        d = (per[m] - per[REF]).dropna()
        pv = float(wilcoxon(d[d != 0]).pvalue) if (d != 0).sum() > 0 else 1.0
        rows.append(dict(method=m, hit5=per[m].mean(), gap=d.mean(), p=pv, sessions=len(d),
                         ll_evals=q[q.method == m].ll_evals.mean() if 'll_evals' in q else np.nan,
                         seconds=q[q.method == m].seconds.mean()))
    return pd.DataFrame(rows).set_index('method')


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run', type=Path)
    ap.add_argument('--beta', type=float, default=3.87, help='G1 setting for S1')
    args = ap.parse_args(argv)
    p = _load(args.run)
    methods = [m for m in ('goal_recog', 'goal_recog_matched', 'smc_32', 'smc_128', 'smc_128_nonull',
                           'smc_128_fixedbeta', 'attention_belief', 'insight_generic') if m in set(p.method)]
    pd.set_option('display.width', 200)
    for name, fam, beta in ((f'S1: G1 at beta={args.beta}', 'G1', args.beta), ('S2: G2', 'G2', None)):
        print(f'## {name}, >= 2 steps before arrival\n')
        print(compare(p, fam, beta, methods).round(3).to_string(), '\n')
    rc = risk_coverage(p)
    print('## S3: selective hit@5 and null false-destination rate\n')
    print(rc.loc[[m for m in methods if m in rc.index]].round(3).to_string())
    return 0


if __name__ == '__main__':
    sys.exit(main())
