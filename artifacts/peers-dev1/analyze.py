"""Analysis of the peers ablation: what other sessions' endpoints add to goal recognition in the
profile experiment's configuration (search-paper tpcds-peers-prereg.md).

    python artifacts/peers-dev1/analyze.py --cells artifacts/peers-dev1/cells/*/ --output artifacts/peers-dev1/analysis

A cell is one `run.py --families GP` output (profile, arm, goal share), read with `gp_eval.load_cell`.
Scoring is the profile experiment's (`gp_eval`; search-paper tpcds-gp-prereg.md):

- a session with a goal is scored against its planted target whether it arrives or not: the mean
  hit@5 (row Jaccard >= 0.5) over its prefixes with at least one observed step and at least two
  steps before its end (arrival, or its last step); sessions with no such prefix are left out;
- a session without a goal has a false-destination rate: the mean, over its prefixes with at least
  one observed step, of "a top-5 candidate matches some plant";
- differences are paired by session, with the session bootstrap of `gp_eval.paired` (2,000
  resamples, seed 0); a seed-level bootstrap (2,000 resamples of the databases, seed 0) and the
  count of seeds with a positive and a negative mean difference are reported beside it;
- each profile and arm is reported with its three goal shares pooled (share 'pooled'; the primary
  analysis, as in the profile experiment) and per share.

`goal_recog_nopeers` is `goal_recog` without other sessions' endpoints among its candidates. On the
same sessions, (goal_recog - ref) - (goal_recog_nopeers - ref) = goal_recog - goal_recog_nopeers,
so that one paired difference is what the endpoints add to every lead.

Files written to --output:
- hit.csv: profile, arm, share, method, hit (mean session hit@5), n (scored sessions with a goal);
- pairs.csv: profile, arm, share, kind ('goal': hit@5 on sessions with a goal; 'nogoal':
  false-destination rate on sessions without one), a, b, mean_a, mean_b, diff, lo, hi (session
  bootstrap), seed_lo, seed_hi, seeds_pos, seeds_neg, n;
- false_dest.csv: profile, arm, share, method, false_dest, n (sessions without a goal);
- pool.csv: profile, arm, share, method, pool_size, pool_recall (the pool holds a description that
  matches the goal; session mean over the scored prefixes, then across sessions), hit_in_pool
  (hit@5 over the scored prefixes whose pool holds a match), n;
- sharing.csv: profile, arm, share, sessions, goal (sessions with a goal), scored,
  shared (share of scored sessions whose goal another session on the database also pursues),
  shared_arrived (... and that other session arrived, so its endpoint is the goal), peer_match
  (share of scored sessions with any other session's endpoint matching the goal, Jaccard >= 0.5
  taken from `crowd`'s pool, see below), and goal_recog - goal_recog_nopeers within the scored
  sessions that have an arrived same-goal peer (diff_with, n_with) and within the rest
  (diff_without, n_without);
- separation.csv: profile, arm, share, method, auroc, n_goal, n_nogoal (gp_eval.separation);
- per_seed.csv: profile, arm, seed, a, b, diff, n (shares pooled);
- cost.csv: method, seconds and ll_evals per scored prefix;
- tables.md: the tables above, for reading.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from tpcds_destinations.gp_eval import BOOT, BOOT_SEED, directed_scores, load_cell, paired, separation, undirected_scores

GR, NP = 'goal_recog', 'goal_recog_nopeers'
PROFILES = ['esw', 'sqlshare', 'rda', 'trivago', 'react_ida']
ARMS = ['shallow-2', 'shallow-1']
REF = {'shallow-2': 'insight_global', 'shallow-1': 'attention_belief'}  # the profile experiment's registered leads
GOAL_PAIRS = [(GR, NP), (GR, 'insight_global'), (NP, 'insight_global'), (GR, 'attention_belief'),
              (NP, 'attention_belief'), (GR, 'crowd'), ('crowd', 'insight_global')]
NOGOAL_PAIRS = [(GR, NP), (GR, 'insight_global'), (NP, 'insight_global')]


def seed_of(units: pd.Index) -> np.ndarray:
    """The database of each unit ('share:seed:session' or 'seed:session')."""
    return np.array([int(u.split(':')[-2]) for u in units])


def seed_boot(d: pd.Series) -> tuple[float, float, int, int]:
    """95% interval of the mean of d when databases (seeds) are resampled, and the number of seeds
    whose own mean is positive and negative."""
    d = d.dropna()
    if d.empty:
        return np.nan, np.nan, 0, 0
    seeds = seed_of(d.index)
    by = {s: d.to_numpy()[seeds == s] for s in np.unique(seeds)}
    keys = list(by)
    rng = np.random.default_rng(BOOT_SEED)
    boots = []
    for _ in range(BOOT):
        pick = rng.integers(len(keys), size=len(keys))
        boots.append(np.concatenate([by[keys[i]] for i in pick]).mean())
    lo, hi = np.quantile(boots, [0.025, 0.975])
    means = np.array([v.mean() for v in by.values()])
    return float(lo), float(hi), int((means > 0).sum()), int((means < 0).sum())


def pair_row(scores: pd.DataFrame, a: str, b: str) -> dict | None:
    if a not in scores or b not in scores:
        return None
    both = scores[[a, b]].dropna()
    m, lo, hi, n = paired(both[a], both[b])
    slo, shi, pos, neg = seed_boot(both[a] - both[b])
    return dict(a=a, b=b, mean_a=float(both[a].mean()) if n else np.nan, mean_b=float(both[b].mean()) if n else np.nan,
                diff=m, lo=lo, hi=hi, seed_lo=slo, seed_hi=shi, seeds_pos=pos, seeds_neg=neg, n=n)


def scored_prefixes(p: pd.DataFrame) -> pd.DataFrame:
    """The prefixes `directed_scores` averages: sessions with a goal, >= 1 observed step, >= 2 before the end."""
    d = p[p.kind != 'null']
    end = np.where(d.arrived, d.arrival, d.n_steps)
    return d[(d.observed >= 1) & (end - d.observed >= 2)]


def sharing_row(p: pd.DataFrame, ds: pd.DataFrame) -> dict:
    sessions = p.drop_duplicates('unit').set_index('unit')
    goal = sessions[sessions.kind != 'null']
    block = goal.index.str.rsplit(':', n=1).str[0]  # share:seed (pooled) or seed: one database's block of sessions
    key = pd.Series(block + '|' + goal.plant.astype(str), index=goal.index)
    n_same = key.map(key.value_counts())
    arrived_same = key.map(goal.arrived.groupby(key).sum()) - goal.arrived.astype(int)
    scored = ds.index
    shared = (n_same > 1).reindex(scored)
    shared_arrived = (arrived_same > 0).reindex(scored)
    out = dict(sessions=len(sessions), goal=len(goal), scored=len(scored), shared=float(shared.mean()),
               shared_arrived=float(shared_arrived.mean()))
    # any other session's endpoint matches the goal: crowd's pool is not recorded, so read it from
    # goal_recog's pool against goal_recog_nopeers' (a match only the endpoints supply) at the scored prefixes
    sp = scored_prefixes(p)
    if {GR, NP} <= set(sp.method.unique()) and 'pool_recall' in sp:
        w = sp[sp.method.isin([GR, NP])].assign(r=lambda x: x.pool_recall.astype(str).str.lower().eq('true'))
        rec = w.pivot_table(index=['unit', 'observed'], columns='method', values='r', aggfunc='max')
        out['peer_match'] = float((rec[GR] > rec[NP]).groupby('unit').max().reindex(scored).fillna(False).mean())
    if GR in ds and NP in ds:
        d = (ds[GR] - ds[NP])
        with_, without = d[shared_arrived.to_numpy()], d[~shared_arrived.to_numpy()]
        out.update(diff_with=float(with_.mean()) if len(with_) else np.nan, n_with=len(with_),
                   diff_without=float(without.mean()) if len(without) else np.nan, n_without=len(without))
    return out


def pool_rows(p: pd.DataFrame, key: dict) -> list[dict]:
    sp = scored_prefixes(p)
    rows = []
    for m in (GR, NP):
        q = sp[sp.method == m]
        if q.empty or 'pool_recall' not in q:
            continue
        q = q.assign(r=q.pool_recall.astype(str).str.lower().eq('true'))
        inpool = q[q.r]
        rows.append(dict(key, method=m, pool_size=float(q.groupby('unit').pool_size.mean().mean()),
                         pool_recall=float(q.groupby('unit').r.mean().mean()),
                         hit_in_pool=float(inpool.hitk.mean()) if len(inpool) else np.nan, n=q.unit.nunique()))
    return rows


def analyse(p: pd.DataFrame, key: dict) -> dict[str, list[dict]]:
    out = {k: [] for k in ('hit', 'pairs', 'false_dest', 'pool', 'sharing', 'separation')}
    ds = directed_scores(p)
    fd, _ = undirected_scores(p)
    for m in ds.columns:
        out['hit'].append(dict(key, method=m, hit=float(ds[m].mean()), n=int(ds[m].notna().sum())))
    for m in fd.columns:
        out['false_dest'].append(dict(key, method=m, false_dest=float(fd[m].mean()), n=int(fd[m].notna().sum())))
    for kind, scores, pairs in (('goal', ds, GOAL_PAIRS), ('nogoal', fd, NOGOAL_PAIRS)):
        for a, b in pairs:
            r = pair_row(scores, a, b)
            if r:
                out['pairs'].append(dict(key, kind=kind, **r))
    out['pool'] = pool_rows(p, key)
    out['sharing'].append(dict(key, **sharing_row(p, ds)))
    for m in (GR, NP):
        if (p.method == m).any():
            auc, npos, nneg = separation(p, m)
            out['separation'].append(dict(key, method=m, auroc=auc, n_goal=npos, n_nogoal=nneg))
    return out


def fmt(x, d=3, sign=False):
    return '' if x is None or (isinstance(x, float) and np.isnan(x)) else f'{x:{"+" if sign else ""}.{d}f}'


def tables(t: dict[str, pd.DataFrame]) -> str:
    L = ['# Peers ablation: goal recognition with and without other sessions\' endpoints', '',
         'hit@5 on sessions with a goal (scored against the assigned goal), goal shares pooled unless a share is given. '
         'Intervals are 95% session bootstraps; seed-level intervals and seed counts are in pairs.csv.', '']
    hit = t['hit'].set_index(['profile', 'arm', 'share', 'method']).hit
    n = t['hit'].set_index(['profile', 'arm', 'share', 'method']).n
    pr = t['pairs'].set_index(['profile', 'arm', 'share', 'kind', 'a', 'b'])
    fdt = t['false_dest'].set_index(['profile', 'arm', 'share', 'method']).false_dest
    pool = t['pool'].set_index(['profile', 'arm', 'share', 'method'])
    sh = t['sharing'].set_index(['profile', 'arm', 'share'])
    sep = t['separation'].set_index(['profile', 'arm', 'share', 'method']).auroc

    def g(series, *k):
        return series.get(k, np.nan)

    def ci(k, d=3):
        if k not in pr.index:
            return ''
        r = pr.loc[k]
        return f'{r["diff"]:+.{d}f} [{r.lo:+.{d}f}, {r.hi:+.{d}f}]'

    L += ['## hit@5, shares pooled', '',
          '| Profile | Arm | n | goal_recog | no peers | crowd | insight_global | attention_belief | goal_recog − no peers [95% CI] | seeds +/− |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for p in PROFILES:
        for a in ARMS:
            if (p, a, 'pooled', GR) not in hit.index:
                continue
            k = (p, a, 'pooled', 'goal', GR, NP)
            L.append(f'| {p} | {a} | {int(n[(p, a, "pooled", GR)])} | ' + ' | '.join(
                fmt(g(hit, p, a, 'pooled', m)) for m in (GR, NP, 'crowd', 'insight_global', 'attention_belief'))
                + f' | {ci(k)} | {int(pr.loc[k].seeds_pos)}/{int(pr.loc[k].seeds_neg)} |')
    L += ['', '## The profile experiment\'s leads, with and without the endpoints (shares pooled)', '',
          '| Profile | Arm | Against | Lead of goal_recog [95% CI] | Lead of no peers [95% CI] |', '|---|---|---|---|---|']
    for p in PROFILES:
        for a in ARMS:
            if (p, a, 'pooled', 'goal', GR, REF[a]) in pr.index:
                L.append(f'| {p} | {a} | {REF[a]} | {ci((p, a, "pooled", "goal", GR, REF[a]))} | '
                         f'{ci((p, a, "pooled", "goal", NP, REF[a]))} |')
    L += ['', '## Per goal share: goal_recog − no peers', '', '| Profile | Arm | 0.25 | 0.5 | 0.75 |', '|---|---|---|---|---|']
    for p in PROFILES:
        for a in ARMS:
            cells = [ci((p, a, s, 'goal', GR, NP)) for s in ('0.25', '0.5', '0.75')]
            if any(cells):
                L.append(f'| {p} | {a} | ' + ' | '.join(cells) + ' |')
    L += ['', '## Goals shared between sessions, and the pool', '',
          '`shared`: share of scored sessions whose goal another session on the database also pursues; `arrived peer`: '
          '... and that session arrived; `peer match`: at some scored prefix only the endpoints put a match for the goal in '
          'the pool. The last columns split goal_recog − no peers by whether an arrived same-goal peer exists.', '',
          '| Profile | Arm | Share | scored | shared | arrived peer | peer match | pool recall (with / without) | pool size (with / without) '
          '| diff, arrived peer (n) | diff, none (n) |', '|---|---|---|---|---|---|---|---|---|---|---|']
    for p in PROFILES:
        for a in ARMS:
            for s in ('pooled', '0.25', '0.5', '0.75'):
                if (p, a, s) not in sh.index:
                    continue
                r = sh.loc[(p, a, s)]
                rec = ' / '.join(fmt(pool.pool_recall.get((p, a, s, m), np.nan)) for m in (GR, NP))
                size = ' / '.join(fmt(pool.pool_size.get((p, a, s, m), np.nan), 0) for m in (GR, NP))
                L.append(f'| {p} | {a} | {s} | {int(r.scored)} | {fmt(r.shared)} | {fmt(r.shared_arrived)} | '
                         f'{fmt(r.get("peer_match", np.nan))} | {rec} | {size} | {fmt(r.diff_with, sign=True)} ({int(r.n_with)}) | '
                         f'{fmt(r.diff_without, sign=True)} ({int(r.n_without)}) |')
    L += ['', '## Sessions without a goal: false-destination rate and separation', '',
          '| Profile | Arm | Share | n | goal_recog | no peers | insight_global | goal_recog − no peers [95% CI] | AUROC (with / without) |',
          '|---|---|---|---|---|---|---|---|---|']
    fn = t['false_dest'].set_index(['profile', 'arm', 'share', 'method']).n
    for p in PROFILES:
        for a in ARMS:
            for s in ('pooled', '0.25', '0.5', '0.75'):
                if (p, a, s, GR) not in fdt.index:
                    continue
                auc = ' / '.join(fmt(sep.get((p, a, s, m), np.nan)) for m in (GR, NP))
                L.append(f'| {p} | {a} | {s} | {int(fn[(p, a, s, GR)])} | ' + ' | '.join(
                    fmt(g(fdt, p, a, s, m)) for m in (GR, NP, 'insight_global')) +
                    f' | {ci((p, a, s, "nogoal", GR, NP))} | {auc} |')
    if 'cost' in t:
        L += ['', '## Cost per scored prefix', '', '| Method | seconds | likelihood evaluations |', '|---|---|---|']
        for _, r in t['cost'].iterrows():
            L.append(f'| {r.method} | {r.seconds:.3f} | {r.ll_evals:.0f} |')
    return '\n'.join(L) + '\n'


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cells', type=Path, nargs='+', required=True)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args(argv)
    cells = [load_cell(d) for d in args.cells if (d / 'points.csv.gz').exists()]
    res = {k: [] for k in ('hit', 'pairs', 'false_dest', 'pool', 'sharing', 'separation')}
    pooled: dict[tuple, list] = {}
    per_seed, cost = [], []
    for c in cells:
        key = dict(profile=c.profile.iloc[0], arm=c.arm.iloc[0], share=str(float(c.share.iloc[0])))
        for k, rows in analyse(c, key).items():
            res[k] += rows
        pooled.setdefault((key['profile'], key['arm']), []).append(c.assign(unit=c.share.astype(str) + ':' + c.unit))
        sp = scored_prefixes(c)
        cost.append(sp.groupby('method')[['seconds', 'll_evals']].agg(['sum', 'count']))
    for (profile, arm), cs in pooled.items():
        p = pd.concat(cs, ignore_index=True)
        key = dict(profile=profile, arm=arm, share='pooled')
        for k, rows in analyse(p, key).items():
            res[k] += rows
        ds = directed_scores(p)
        seeds = seed_of(ds.index)
        for a, b in ((GR, NP), (GR, REF[arm]), (NP, REF[arm])):
            if a in ds and b in ds:
                d = (ds[a] - ds[b])
                for s in np.unique(seeds):
                    x = d[seeds == s].dropna()
                    per_seed.append(dict(profile=profile, arm=arm, seed=int(s), a=a, b=b, diff=float(x.mean()), n=len(x)))
    args.output.mkdir(parents=True, exist_ok=True)
    t = {k: pd.DataFrame(v) for k, v in res.items()}
    tot = sum(cost[1:], cost[0]) if cost else None
    if tot is not None:
        t['cost'] = pd.DataFrame(dict(method=tot.index, seconds=(tot[('seconds', 'sum')] / tot[('seconds', 'count')]).to_numpy(),
                                      ll_evals=(tot[('ll_evals', 'sum')] / tot[('ll_evals', 'count')]).to_numpy()))
    t['per_seed'] = pd.DataFrame(per_seed)
    for k, df in t.items():
        df.to_csv(args.output / f'{k}.csv', index=False)
    (args.output / 'tables.md').write_text(tables(t))
    print((args.output / 'tables.md').read_text())
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
