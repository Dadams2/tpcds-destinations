"""Tables for the two controls from one sweep's points (search-paper tpcds-controls-prereg.md).

    python artifacts/controls-dev1/analyze.py artifacts/controls-dev1/sweep --output artifacts/controls-dev1/analysis

Slice (the goal-directed experiment's): `unique` sessions with a destination that arrive, prefixes
with one or more observed actions and two or more steps before arrival. hit@5 is averaged over a
session's prefixes, then over sessions. A paired difference is over sessions; its test is a
two-sided Wilcoxon signed-rank test on the non-zero differences (as `run.verdicts`); its intervals
are a session bootstrap of the mean and a seed-level bootstrap (the seeds resampled with
replacement, the pooled session mean recomputed), 2,000 resamples each, generator seed 0, as in
artifacts/posthoc-review1/common.py.

Writes hit.csv, pairs.csv, per_seed.csv, sessions.csv, pool.csv, across.csv and tables.md.
"""
import argparse
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from tpcds_destinations.run import _prepare

BOOT, BOOT_SEED = 2000, 0
G1, GR = 'G1 beta=3.87', 'GR'
CURRENT = 'pool_overlap@count:0'  # the secondary variant: the pool against the current filters only
METHODS = ['goal_recog', 'goal_recog_matched', 'pool_overlap', CURRENT, 'attention_belief', 'insight_generic',
           'insight_global']
# (setting, a, b): the difference a - b, paired by session
PAIRS = [
    (G1, 'goal_recog', 'pool_overlap'), (G1, 'pool_overlap', 'insight_generic'),
    (G1, 'pool_overlap', 'insight_global'), (G1, 'pool_overlap', 'attention_belief'),
    (G1, 'goal_recog', 'insight_generic'), (G1, 'goal_recog', 'insight_global'),
    (G1, 'goal_recog', 'goal_recog_matched'), (G1, 'pool_overlap', CURRENT), (G1, CURRENT, 'insight_generic'),
    (GR, 'goal_recog', 'insight_generic'), (GR, 'goal_recog', 'insight_global'),
    (GR, 'goal_recog', 'pool_overlap'), (GR, 'pool_overlap', 'insight_generic'),
    (GR, 'pool_overlap', 'insight_global'), (GR, 'goal_recog', 'attention_belief'),
    (GR, 'goal_recog', 'goal_recog_matched'), (GR, 'pool_overlap', CURRENT),
]


def session_boot(d) -> tuple[float, float]:
    d = np.asarray(d, dtype=float)
    rng = np.random.default_rng(BOOT_SEED)
    lo, hi = np.quantile(d[rng.integers(len(d), size=(BOOT, len(d)))].mean(1), [0.025, 0.975])
    return float(lo), float(hi)


def seed_boot(d: pd.Series) -> tuple[float, float]:
    """d is indexed by (seed, session). Resample seeds; a seed drawn twice counts twice."""
    by = {s: g.to_numpy(dtype=float) for s, g in d.groupby(level='seed')}
    seeds = sorted(by)
    sums = np.array([by[s].sum() for s in seeds])
    ns = np.array([len(by[s]) for s in seeds], dtype=float)
    idx = np.random.default_rng(BOOT_SEED).integers(len(seeds), size=(BOOT, len(seeds)))
    lo, hi = np.quantile(sums[idx].sum(1) / ns[idx].sum(1), [0.025, 0.975])
    return float(lo), float(hi)


def eligible(p: pd.DataFrame) -> pd.DataFrame:
    return p[(p.sharing == 'unique') & (p.group == 'search') & (p.kind != 'null') & p.arrived
             & (p.steps_before >= 2) & (p.observed >= 1)]


def pair_row(per: pd.DataFrame, setting: str, a: str, b: str, seeds: list) -> tuple[dict, dict]:
    d = (per[a] - per[b]).dropna()
    nz = d[d != 0]
    lo, hi = session_boot(d)
    slo, shi = seed_boot(d)
    by_seed = d.groupby(level='seed').mean().reindex(seeds)
    row = dict(setting=setting, a=a, b=b, n=len(d), mean_a=per.loc[d.index, a].mean(), mean_b=per.loc[d.index, b].mean(),
               diff=d.mean(), wilcoxon_p=float(wilcoxon(nz).pvalue) if len(nz) else 1.0,
               session_lo=lo, session_hi=hi, seed_lo=slo, seed_hi=shi,
               seeds_positive=int((by_seed > 0).sum()), seeds_negative=int((by_seed < 0).sum()),
               seed_min=by_seed.min(), seed_max=by_seed.max())
    return row, dict(setting=setting, a=a, b=b, **{f's{s}': by_seed[s] for s in seeds},
                     **{f'n{s}': int(d.groupby(level='seed').size().reindex(seeds).fillna(0)[s]) for s in seeds})


def md(df: pd.DataFrame, fmt: dict | None = None, default='{:.3f}') -> str:
    fmt = fmt or {}
    cols = [str(c) for c in df.columns]
    lines = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for _, r in df.iterrows():
        cells = []
        for c in df.columns:
            v = r[c]
            if isinstance(v, (float, np.floating)):
                cells.append('' if pd.isna(v) else fmt.get(c, default).format(v))
            else:
                cells.append(str(v))
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run', type=Path)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args(argv)
    if args.output.exists():
        print(f'{args.output} exists; never overwritten', file=sys.stderr)
        return 1
    p = _prepare(pd.read_csv(args.run / 'points.csv.gz', low_memory=False))
    p = p[(p.sharing == 'unique') & (p.group == 'search')]
    seeds = sorted(int(s) for s in p.seed.unique())
    methods = [m for m in METHODS if m in set(p.method)] + sorted(set(p.method) - set(METHODS))
    e = eligible(p)
    settings = [s for s in (G1, GR) if s in set(p.setting)] + sorted(set(p.setting) - {G1, GR})

    # sessions: arrival, eligibility, realised directedness
    sess = p[p.kind != 'null'].drop_duplicates(['setting', 'seed', 'session'])
    el = e.drop_duplicates(['setting', 'seed', 'session', 'observed']).groupby(['setting', 'seed', 'session']).size()
    rows = []
    for s in settings:
        g = sess[sess.setting == s].set_index(['seed', 'session'])
        k = el.loc[s] if s in el.index.get_level_values(0) else pd.Series(dtype=float)
        rows.append(dict(setting=s, sessions=len(g), arrived=int(g.arrived.sum()), arrival_rate=g.arrived.mean(),
                         eligible_sessions=len(k), eligible_prefixes=int(k.sum()),
                         prefixes_per_session=k.mean() if len(k) else np.nan,
                         arrival_step=g[g.arrived].arrival.mean(), steps=g.n_steps.mean(),
                         improving=g.improving.mean(), improving_eligible=g.loc[k.index].improving.mean() if len(k) else np.nan,
                         eligible_per_seed=' '.join(str(int(k.groupby(level='seed').size().reindex(seeds).fillna(0)[x]))
                                                    for x in seeds) if len(k) else ''))
    sessions = pd.DataFrame(rows)

    hit_rows, pair_rows, seed_rows, pool_rows = [], [], [], []
    pers = {}
    for s in settings:
        per = e[e.setting == s].groupby(['seed', 'session', 'method']).hitk.mean().unstack('method')
        pers[s] = per
        for m in methods:
            if m in per and per[m].notna().any():
                x = per[m].dropna()
                lo, hi = session_boot(x)
                slo, shi = seed_boot(x)
                by_seed = x.groupby(level='seed').mean()
                hit_rows.append(dict(setting=s, method=m, n=len(x), hit5=x.mean(), session_lo=lo, session_hi=hi,
                                     seed_lo=slo, seed_hi=shi, seed_min=by_seed.min(), seed_max=by_seed.max()))
        for (ps, a, b) in PAIRS:
            if ps == s and a in per and b in per:
                r, sr = pair_row(per, s, a, b, seeds)
                pair_rows.append(r)
                seed_rows.append(sr)
        # the pool: is the destination in it, and where each ranker puts it
        g = e[(e.setting == s) & e.method.isin(['goal_recog', 'pool_overlap', 'goal_recog_matched'])]
        if 'pool_recall' in g and len(g):
            for m, gm in g.groupby('method'):
                gm = gm.assign(pool_recall=gm.pool_recall.astype(float), top5=(gm.pool_rank >= 0) & (gm.pool_rank < 5),
                               rank_in=gm.pool_rank.where(gm.pool_rank >= 0))
                per_s = gm.groupby(['seed', 'session']).agg(pool_size=('pool_size', 'mean'), recall=('pool_recall', 'mean'),
                                                            top5=('top5', 'mean'), rank=('rank_in', 'median'))
                pool_rows.append(dict(setting=s, method=m, n=len(per_s), pool_size=per_s.pool_size.mean(),
                                      pool_recall=per_s.recall.mean(), hit5_given_in_pool=(
                                          gm[gm.pool_recall == 1].groupby(['seed', 'session']).top5.mean().mean()),
                                      median_rank_when_in_pool=gm.rank_in.median()))
    hit, pairs, per_seed, pool = map(pd.DataFrame, (hit_rows, pair_rows, seed_rows, pool_rows))

    # across settings: the same plant on the same database under G1 and under GR (sessions eligible in both)
    across = []
    if G1 in pers and GR in pers:
        both = pers[G1].index.intersection(pers[GR].index)
        for m in methods:
            if m in pers[G1] and m in pers[GR]:
                d = (pers[GR].loc[both, m] - pers[G1].loc[both, m]).dropna()
                if len(d):
                    lo, hi = session_boot(d)
                    slo, shi = seed_boot(d)
                    across.append(dict(what=f'{m}: GR - G1', n=len(d), g1=pers[G1].loc[d.index, m].mean(),
                                       gr=pers[GR].loc[d.index, m].mean(), diff=d.mean(), session_lo=lo, session_hi=hi,
                                       seed_lo=slo, seed_hi=shi))
        for a, b in (('goal_recog', 'insight_generic'), ('goal_recog', 'insight_global'), ('goal_recog', 'pool_overlap')):
            if all(x in pers[s] for x in (a, b) for s in (G1, GR)):
                d = ((pers[GR].loc[both, a] - pers[GR].loc[both, b]) - (pers[G1].loc[both, a] - pers[G1].loc[both, b])).dropna()
                lo, hi = session_boot(d)
                slo, shi = seed_boot(d)
                across.append(dict(what=f'lead {a} - {b}: GR - G1', n=len(d),
                                   g1=(pers[G1].loc[d.index, a] - pers[G1].loc[d.index, b]).mean(),
                                   gr=(pers[GR].loc[d.index, a] - pers[GR].loc[d.index, b]).mean(), diff=d.mean(),
                                   session_lo=lo, session_hi=hi, seed_lo=slo, seed_hi=shi))
    across = pd.DataFrame(across)

    args.output.mkdir(parents=True)
    for name, df in (('hit', hit), ('pairs', pairs), ('per_seed', per_seed), ('sessions', sessions), ('pool', pool),
                     ('across', across)):
        df.to_csv(args.output / f'{name}.csv', index=False)
    timeouts = p[p.timeout.astype(str).isin(['True', '1', '1.0'])].groupby(['setting', 'method']).size()
    cost = e.groupby(['setting', 'method'])[['seconds', 'queries', 'll_evals']].mean().reset_index()
    cost.to_csv(args.output / 'cost.csv', index=False)

    pm = '{:+.3f}'
    out = [f'# Controls: tables from `{args.run}`', '',
           f'Seeds {seeds[0]}-{seeds[-1]} ({len(seeds)}). Slice: unique sessions that arrive, one or more actions observed, '
           'two or more steps before arrival. Intervals are 95%.', '',
           '## Sessions', '', md(sessions, {'prefixes_per_session': '{:.2f}', 'arrival_step': '{:.2f}', 'steps': '{:.2f}'}), '',
           '`improving` is the share of filter and relax moves that reduce the predicate mismatch '
           '(`run._improving_share`), over all sessions with a destination and over the eligible ones.', '',
           '## hit@5', '', md(hit), '',
           '## Paired differences (a - b, over sessions)', '',
           md(pairs, {c: pm for c in ('diff', 'session_lo', 'session_hi', 'seed_lo', 'seed_hi', 'seed_min', 'seed_max')}
              | {'wilcoxon_p': '{:.2g}'}), '',
           '## Per-seed differences', '',
           md(per_seed[['setting', 'a', 'b'] + [f's{s}' for s in seeds]], default=pm), '',
           'Eligible sessions per seed: ' + '; '.join(
               f'{r.setting}: {r.eligible_per_seed}' for r in sessions.itertuples()), '',
           '## The pool', '', md(pool, {'pool_size': '{:.0f}', 'median_rank_when_in_pool': '{:.0f}'}), '',
           '`pool_recall`: share of eligible prefixes whose pool holds a candidate matching the destination '
           '(row Jaccard 0.5 or more), averaged within a session and then across. `hit5_given_in_pool`: when it does, '
           'how often the ranker puts such a candidate in its top five.', '']
    if len(across):
        out += ['## The same plants under G1 and under GR (reported, not decided)', '',
                md(across, {c: pm for c in ('diff', 'session_lo', 'session_hi', 'seed_lo', 'seed_hi')}), '']
    out += ['## Cost per eligible prefix (means)', '', md(cost, {'queries': '{:.1f}', 'll_evals': '{:.0f}'}), '',
            'Method timeouts or failures: ' + (timeouts.to_string() if len(timeouts) else 'none'), '']
    (args.output / 'tables.md').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
