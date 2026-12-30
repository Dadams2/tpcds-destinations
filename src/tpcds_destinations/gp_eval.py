"""Analysis of GP v2 runs (process-model analysts on shallow plants; process-model-plan.md).

A cell is one `run.py --families GP` output directory: one profile, arm, directed share and
rationality (`--process-rationality`, beta; 'label' when the run follows the progress label, as
GP v2 did).

**Directed sessions** are scored against their planted target whether they arrive or not.
A session's end is its arrival step if it arrives and its last step otherwise. Its
score for a method is the mean hit@5 over its prefixes with at least one observed step
and at least two steps before the end (observed >= 1, end - observed >= 2). Sessions
without such a prefix are left out.

**Undirected sessions** have no target. Their false-destination rate for a method is the
mean, over prefixes with at least one observed step, of "a top-5 candidate matches some
plant" (Jaccard >= 0.5); `answered` is the share of those prefixes with any candidate.
`goal_recog` always answers, so its abstention is measured as separation: the AUROC of its
top score between directed and undirected sessions (`separation`).

Differences between methods are paired by session, with a session bootstrap (2,000
resamples, seed 0) for the 95% interval, as in the earlier pre-registrations. Each profile
and arm is reported per share and with its shares pooled (share empty).

**Rationality trend.** Where a profile, arm and share has cells at two or more betas, the
difference d(beta) = goal_recog - reference (directed hit@5, as above) is compared across them:
`beta_contrast` is d at the largest beta minus d at the smallest, and `beta_slope` is the
least-squares slope of d over the betas' ranks (0, 1, 2, ...). Cells hold different sessions, so
the bootstrap resamples sessions within each cell independently (2,000 resamples, seed 0).

**Behaviour dials** (dials.py; cells keyed by `dials`, the setting's label, 'off' without dials).
A session's goals change (switches, adoptions), so each prefix is also scored against the goal
active after its last observed step (`hit_active`, the primary measure), the session's final goal
(`hit_final`) and any goal it pursued (`hit_any`), over the same prefixes as directed sessions
(observed >= 1, end - observed >= 2, end = arrival or the last step; a stop rule's acceptance is the
last step), for every session with an active goal at that prefix (undirected sessions count from
an adoption on). `switch_lag`: after each goal change at a prefix, the steps until the method's top
5 contains the new goal while it stays active (unit mean over changes it names; `switch_named`
is the share of changes it names). `sat_hit`: top 5 contains the state a stop rule accepted,
at prefixes two or more steps before it. Session rates: adoption, satisfaction, switches, length.

**Dial contrasts** (`contrast_rows`). Within a profile, arm, share and beta, each dial cell is
compared with the cell without dials: d = goal_recog - reference on `hit_active` per session, and
the contrast d(dial) - d(off) is paired by session (cells with the same seeds hold the same
sessions until a dial acts), with the session bootstrap. Green's rule with escalation is compared
with the fixed budget of the same b0 on directed arrival, paired by session.

**Realised sessions.** `grounding` compares undirected generated sessions
(`process_sim generate`; no target, so no arrival cuts them short) with the real log they
were fitted to: length KS and action-mix total variation (process_model.compare).

    python -m tpcds_destinations.gp_eval --cells artifacts/gp-v2-dev/cells/* \\
        --generated artifacts/gp-v2-dev/generated --real-steps <exploration-logs>/steps.parquet \\
        --output artifacts/gp-v2-dev/analysis
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

LOCAL = ['attention_belief', 'predicate_relax', 'current']
MINERS = ['insight_global', 'insight_generic']
BOOT, BOOT_SEED = 2000, 0


def load_cell(d: Path) -> pd.DataFrame:
    """A cell's search points, with its profile, arm and share. The kind 'null' is kept as a
    string (pandas would read it as missing)."""
    c = json.loads((d / 'config.json').read_text())
    p = pd.read_csv(d / 'points.csv.gz', keep_default_na=False, na_values=[''], low_memory=False)
    p = p[p.group == 'search'].copy()
    for col in ('hitk', 'arrived'):
        p[col] = p[col].astype(str).str.lower().eq('true')
    p['profile'], p['arm'], p['share'] = c['process_profile'], c['process_arm'], float(c['process_share'])
    p['rationality'] = rationality_label(c.get('process_rationality'))
    from .dials import label
    p['dials'] = label(c.get('gen', {}).get('process_dials'))
    for col in ('hit_active', 'hit_final', 'hit_any', 'hit_sat', 'adopted'):
        if col in p:  # True / False / missing (no active goal) -> 1.0 / 0.0 / NaN
            p[col] = p[col].map(lambda v: {'true': 1.0, 'false': 0.0, '1.0': 1.0, '0.0': 0.0}.get(str(v).lower(),
                                                                                                   np.nan))
    if 'goal' in p:
        p['goal'] = p.goal.fillna('').astype(str)
    elif 'plant' in p:
        # no dials: the one goal is the planted target, so the dial measures equal hit@5 on directed sessions
        directed = p.kind != 'null'
        for col in ('hit_active', 'hit_final', 'hit_any'):
            p[col] = np.where(directed, p.hitk.astype(float), np.nan)
        p['goal'] = np.where(directed, p.plant.fillna('').astype(str), '')
    p['unit'] = p.seed.astype(str) + ':' + p.session.astype(str)
    return p


def window(p: pd.DataFrame) -> pd.DataFrame:
    """Prefixes with at least one observed step and two or more before the end (arrival, or the
    last step, which is a stop rule's acceptance when one fired)."""
    end = np.where(p.arrived, p.arrival, p.n_steps)
    return p[(p.observed >= 1) & (end - p.observed >= 2)]


def goal_scores(p: pd.DataFrame, col: str = 'hit_active') -> pd.DataFrame:
    """unit x method: mean of `col` (hit_active, hit_final, hit_any, hit_sat) over the window's
    prefixes where it is defined."""
    if col not in p:
        return pd.DataFrame()
    d = window(p).dropna(subset=[col])
    return d.pivot_table(index='unit', columns='method', values=col, aggfunc='mean')


def switch_lags(p: pd.DataFrame) -> pd.DataFrame:
    """unit x method: (mean lag over named goal changes, share of changes named); see module doc."""
    rows = []
    q = p[p.goal != ''].sort_values('observed')
    for (unit, method), g in q.groupby(['unit', 'method']):
        goals, hits, obs = g.goal.to_numpy(), g.hit_active.to_numpy(), g.observed.to_numpy()
        lags = []
        changes = [i for i in range(1, len(goals)) if goals[i] != goals[i - 1]]
        for i in changes:
            lag = np.nan
            for j in range(i, len(goals)):
                if goals[j] != goals[i]:
                    break
                if hits[j] == 1.0:
                    lag = obs[j] - obs[i]
                    break
            lags.append(lag)
        if lags:
            lags = np.array(lags, dtype=float)
            rows.append(dict(unit=unit, method=method, lag=np.nanmean(lags) if np.isfinite(lags).any() else np.nan,
                             named=float(np.isfinite(lags).mean()), changes=len(lags)))
    return pd.DataFrame(rows, columns=['unit', 'method', 'lag', 'named', 'changes'])


def rationality_label(r) -> str:
    """A cell's beta as a string: 'label' (None, follow the progress label), '0.0', '3.87', 'inf'."""
    return 'label' if r is None else repr(float(r))


def directed_scores(p: pd.DataFrame) -> pd.DataFrame:
    """unit x method: mean hit@5 over a directed session's prefixes >= 2 steps before its end."""
    d = p[p.kind != 'null']
    end = np.where(d.arrived, d.arrival, d.n_steps)
    d = d[(d.observed >= 1) & (end - d.observed >= 2)]
    return d.pivot_table(index='unit', columns='method', values='hitk', aggfunc='mean')


def undirected_scores(p: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """unit x method: false-destination rate and answered rate of undirected sessions."""
    u = p[(p.kind == 'null') & (p.observed >= 1)]
    fd = u.pivot_table(index='unit', columns='method', values='hitk', aggfunc='mean')
    ans = u.assign(a=u.n_cands > 0).pivot_table(index='unit', columns='method', values='a', aggfunc='mean')
    return fd, ans


def separation(p: pd.DataFrame, method: str = 'goal_recog') -> tuple[float, int, int]:
    """AUROC of a method's top score (score1, unit mean over prefixes with at least one observed
    step and two before the end) between directed and undirected sessions: how well its
    confidence tells a session with a target from one without, at any threshold."""
    q = p[p.method == method]
    end = np.where(q.arrived, q.arrival, q.n_steps)
    q = q[(q.observed >= 1) & (end - q.observed >= 2)]
    u = q.groupby('unit').agg(score=('score1', 'mean'), directed=('kind', lambda k: k.iloc[0] != 'null')).dropna()
    pos, neg = u.score[u.directed].to_numpy(), u.score[~u.directed].to_numpy()
    if len(pos) == 0 or len(neg) == 0:
        return np.nan, len(pos), len(neg)
    ranks = pd.Series(np.r_[pos, neg]).rank().to_numpy()
    auc = (ranks[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))
    return float(auc), len(pos), len(neg)


def paired(x: pd.Series, y: pd.Series) -> tuple[float, float, float, int]:
    """Mean of x - y over units with both, and its 95% session-bootstrap interval."""
    d = (x - y).dropna().to_numpy()
    if len(d) == 0:
        return np.nan, np.nan, np.nan, 0
    rng = np.random.default_rng(BOOT_SEED)
    boots = d[rng.integers(len(d), size=(BOOT, len(d)))].mean(1)
    lo, hi = np.quantile(boots, [0.025, 0.975])
    return float(d.mean()), float(lo), float(hi), len(d)


def cell_rows(p: pd.DataFrame) -> list[dict]:
    """The comparisons of one cell (tpcds-gp-prereg.md)."""
    key = dict(profile=p.profile.iloc[0], arm=p.arm.iloc[0], share=p.share.iloc[0],
               rationality=p.rationality.iloc[0] if 'rationality' in p else 'label',
               dials=p.dials.iloc[0] if 'dials' in p else 'off')
    sessions = p.drop_duplicates('unit')
    directed = sessions[sessions.kind != 'null']
    base = dict(key, sessions=len(sessions), directed=len(directed),
                arrived=float(directed.arrived.mean()) if len(directed) else np.nan)
    ds = directed_scores(p)
    fd, ans = undirected_scores(p)
    rows = []
    for m in ds.columns:
        rows.append(dict(base, measure='hit', method=m, value=float(ds[m].mean()), n=int(ds[m].notna().sum())))
    for m in fd.columns:
        rows.append(dict(base, measure='false_dest', method=m, value=float(fd[m].mean()), n=int(fd[m].notna().sum())))
        rows.append(dict(base, measure='answered', method=m, value=float(ans[m].mean()), n=int(ans[m].notna().sum())))
    for r in refs_for(key['arm']):
        if 'goal_recog' in ds and r in ds:
            m, lo, hi, n = paired(ds['goal_recog'], ds[r])
            rows.append(dict(base, measure='hit_diff', method=f'goal_recog - {r}', value=m, lo=lo, hi=hi, n=n))
    auc, npos, nneg = separation(p)
    rows.append(dict(base, measure='separation_auc', method='goal_recog', value=auc, n=npos + nneg))
    if 'hit_active' in p:
        rows += dial_rows(p, base, key['arm'])
    for r in MINERS:
        if 'goal_recog' in fd and r in fd:
            m, lo, hi, n = paired(fd['goal_recog'], fd[r])
            rows.append(dict(base, measure='false_dest_diff', method=f'goal_recog - {r}', value=m, lo=lo, hi=hi, n=n))
    return rows


COMPARE = ['insight_global', 'attention_belief', 'insight_generic', 'predicate_relax', 'current', 'random']


def dial_rows(p: pd.DataFrame, base: dict, arm: str) -> list[dict]:
    """The dial measures of one cell (module doc)."""
    rows = []
    sessions = p.drop_duplicates('unit')
    n = len(sessions)
    lengths = sessions.n_steps.astype(float)
    session_rates = dict(mean_steps=float(lengths.mean()),
                         adopted=float(sessions.adopted.mean()) if 'adopted' in sessions else np.nan,
                         adopted_undirected=float(sessions[sessions.kind == 'null'].adopted.mean())
                         if 'adopted' in sessions and (sessions.kind == 'null').any() else np.nan,
                         satisfied=float((sessions.satisfied_at >= 0).mean()) if 'satisfied_at' in sessions else np.nan,
                         switches=float(sessions.n_switches.mean()) if 'n_switches' in sessions else np.nan,
                         noticed=float(sessions.n_noticed.mean()) if 'n_noticed' in sessions else np.nan,
                         with_goal=float((sessions.n_goals > 0).mean()) if 'n_goals' in sessions else np.nan)
    if 'end' in sessions:
        for e, v in sessions.end.value_counts(normalize=True).items():
            session_rates[f'end_{e}'] = float(v)
    for k, v in session_rates.items():
        rows.append(dict(base, measure=k, method='', value=v, n=n))
    scores = {c: goal_scores(p, c) for c in ('hit_active', 'hit_final', 'hit_any', 'hit_sat')}
    for c, ds in scores.items():
        for m in ds.columns:
            rows.append(dict(base, measure=c, method=m, value=float(ds[m].mean()), n=int(ds[m].notna().sum())))
        if 'goal_recog' in ds:
            for r in COMPARE:
                if r in ds:
                    m_, lo, hi, k = paired(ds['goal_recog'], ds[r])
                    rows.append(dict(base, measure=f'{c}_diff', method=f'goal_recog - {r}', value=m_, lo=lo, hi=hi,
                                     n=k))
    lags = switch_lags(p)
    for m, g in lags.groupby('method'):
        rows.append(dict(base, measure='switch_lag', method=m, value=float(g.lag.mean()), n=int(g.lag.notna().sum())))
        rows.append(dict(base, measure='switch_named', method=m, value=float(g.named.mean()), n=len(g)))
    return rows


def contrast_rows(cells: list[pd.DataFrame], refs=('insight_global', 'attention_belief')) -> list[dict]:
    """Dial contrasts within a profile, arm, share and beta (module doc, 'Dial contrasts').

    - `dial_contrast`: for every dial cell B against the cell without dials A ('off'),
      d_B - d_A with d = hit_active(goal_recog) - hit_active(ref) per session. Cells with the
      same seeds hold the same sessions (the dials draw from their own stream), so the difference
      is paired by session (units in both cells) with the session bootstrap.
    - `arrival_contrast`: Green's rule with escalation (g > 0) against the fixed budget with the
      same b0 (g 0): directed sessions' arrival, paired by session."""
    rows = []
    groups: dict[tuple, dict[str, pd.DataFrame]] = {}
    for c in cells:
        key = (c.profile.iloc[0], c.arm.iloc[0], c.share.iloc[0], c.rationality.iloc[0])
        groups.setdefault(key, {})[c.dials.iloc[0] if 'dials' in c else 'off'] = c
    for (profile, arm, share, beta), by in groups.items():
        base = dict(profile=profile, arm=arm, share=share, rationality=beta)
        if 'off' in by:
            a = goal_scores(by['off'], 'hit_active')
            for label, c in by.items():
                if label == 'off':
                    continue
                b = goal_scores(c, 'hit_active')
                for r in refs:
                    if not all(x in d for d in (a, b) for x in ('goal_recog', r)):
                        continue
                    m, lo, hi, n = paired(b['goal_recog'] - b[r], a['goal_recog'] - a[r])
                    rows.append(dict(base, dials=label, measure='dial_contrast', method=f'goal_recog - {r}',
                                     value=m, lo=lo, hi=hi, n=n))
        for label, c in by.items():
            if not label.startswith('green:') or 'g=0' in label:
                continue
            params = dict(x.split('=') for x in label.split(':', 1)[1].split(','))
            fixed = f"green:b0={params['b0']},g=0"
            if fixed not in by:
                continue
            arr = [x[x.kind != 'null'].drop_duplicates('unit').set_index('unit').arrived.astype(float)
                   for x in (c, by[fixed])]
            m, lo, hi, n = paired(arr[0], arr[1])
            rows.append(dict(base, dials=label, measure='arrival_contrast', method=f'vs {fixed}', value=m, lo=lo,
                             hi=hi, n=n))
    return rows


def refs_for(arm: str) -> list[str]:
    return (LOCAL if arm == 'shallow-1' else []) + MINERS


def trend_rows(cells: list[pd.DataFrame]) -> list[dict]:
    """goal_recog - reference across betas, per profile, arm and share (module doc)."""
    groups: dict[tuple, dict[float, pd.DataFrame]] = {}
    for c in cells:
        r = c.rationality.iloc[0]
        if r != 'label':
            groups.setdefault((c.profile.iloc[0], c.arm.iloc[0], c.share.iloc[0],
                               c.dials.iloc[0] if 'dials' in c else 'off'), {})[float(r)] = c
    rows = []
    for (profile, arm, share, dial), by_beta in groups.items():
        if len(by_beta) < 2:
            continue
        betas = sorted(by_beta)
        scores = [directed_scores(by_beta[b]) for b in betas]
        for ref in refs_for(arm):
            if not all('goal_recog' in d and ref in d for d in scores):
                continue
            diffs = [(d['goal_recog'] - d[ref]).dropna().to_numpy() for d in scores]
            if any(len(x) == 0 for x in diffs):
                continue
            ranks = np.arange(len(betas), dtype=float)
            w = (ranks - ranks.mean()) / ((ranks - ranks.mean()) ** 2).sum()  # OLS slope weights
            rng = np.random.default_rng(BOOT_SEED)
            boot = np.stack([x[rng.integers(len(x), size=(BOOT, len(x)))].mean(1) for x in diffs], 1)
            means = np.array([x.mean() for x in diffs])
            base = dict(profile=profile, arm=arm, share=share, dials=dial, method=f'goal_recog - {ref}',
                        betas=' '.join(map(repr, betas)), n=int(sum(len(x) for x in diffs)))
            for measure, est, bs in (('beta_contrast', means[-1] - means[0], boot[:, -1] - boot[:, 0]),
                                     ('beta_slope', means @ w, boot @ w)):
                lo, hi = np.quantile(bs, [0.025, 0.975])
                rows.append(dict(base, measure=measure, value=float(est), lo=float(lo), hi=float(hi)))
    return rows


def grounding(generated: Path, real_steps: Path) -> pd.DataFrame:
    """Undirected realised sessions against the real log: length KS and action-mix TV."""
    from query_data_predictor.process_model import compare, session_stats
    real = pd.read_parquet(real_steps)
    rows = []
    for d in sorted(Path(generated).iterdir()):
        if not (d / 'labels.csv').exists():
            continue
        s = json.loads((d / 'summary.json').read_text())
        lab = pd.read_csv(d / 'labels.csv')
        steps = pd.read_parquet(d / 'steps.parquet')
        und = set(lab[~lab.directed].session.astype(str))
        sim = steps[steps.session.astype(str).isin(und)]
        r = real[real.dataset == s['profile']]
        real_stats = session_stats(r) if len(r) else literature_reference(s['model'])
        if not len(sim):  # every session directed: compare the directed ones only
            sim = steps
        c = compare(real_stats, session_stats(sim))
        # directed sessions too: only they depend on the rationality (cut short by arrival)
        dset = set(lab[lab.directed].session.astype(str))
        cd = compare(real_stats, session_stats(steps[steps.session.astype(str).isin(dset)])) if dset else None
        dirl = lab[lab.directed]
        undl = lab[~lab.directed]
        counts = {}
        if 'n_infeasible' in lab:  # GP v2 realisation counts, undirected sessions (process_sim.ProcessAnalyst)
            moves = undl.steps.sum()
            counts = dict(infeasible_per_step=float(undl.n_infeasible.sum() / max(moves + undl.n_infeasible.sum()
                                                                                    - undl.n_skipped.sum(), 1)),
                          skipped_per_step=float(undl.n_skipped.sum() / max(moves, 1)),
                          ended_infeasible=float(undl.n_ended_infeasible.mean()),
                          capped=float(undl.n_capped.mean()))
        if 'end' in lab:  # dials (dials.py): how sessions ended, adoption and satisfaction
            counts.update({f'end_{k}': float(v) for k, v in lab.end.value_counts(normalize=True).items()})
            counts.update(adopted=float(lab.adopted.mean()), satisfied=float(lab.satisfied_at.notna().mean()),
                          goals=float(lab.n_goals.mean()), steps_mean=float(lab.steps.mean()))
        rows.append(dict(profile=s['profile'], arm=s.get('arm'), rationality=rationality_label(s.get('rationality')),
                         dials=s.get('dials_label', 'off'),
                         length_model=s.get('length_model'),
                         infeasible=s.get('infeasible', 'redraw'), max_steps=s.get('max_steps', 60),
                         sessions=len(lab), directed=len(dirl),
                         arrived=float(dirl.arrival.notna().mean()) if len(dirl) else np.nan,
                         len_ks=c['len_ks'], len_median_real=c['len_median'][0], len_median_gp=c['len_median'][1],
                         len_p90_real=c['len_p90'][0], len_p90_gp=c['len_p90'][1], mix_tv=c['mix_tv'],
                         len_ks_directed=cd['len_ks'] if cd else np.nan,
                         len_median_directed=cd['len_median'][1] if cd else np.nan,
                         mix_tv_directed=cd['mix_tv'] if cd else np.nan, **counts))
    return pd.DataFrame(rows)


def literature_reference(model_path: str, n: int = 4000) -> dict:
    """For a model with no real log (the literature base, dials.literature_model_spec): its own
    lengths (sampled) and stationary action mix, so drift is measured against what the model
    intends."""
    from query_data_predictor.process_model import ACT, ACTIONS, ProcessModel
    spec = json.loads(Path(model_path).read_text())
    m = ProcessModel.from_json(spec)
    rng = np.random.default_rng(BOOT_SEED)
    w = m.pi[0]
    states = rng.choice(m.n, size=n, p=w)
    lengths = np.array([m.draw_length(0, int(z), rng) for z in states]) if m.length is not None else np.zeros(0)
    mix = (w[:, None] * m.act[m.emode, 0, ACT['start']]).sum(0)
    mix = {a: float(mix[i]) / float(mix.sum()) for i, a in enumerate(ACTIONS) if a not in ('start', 'stop')}
    return dict(lengths=lengths, mix=mix, revisit=mix.get('backtrack', 0) + mix.get('switch', 0), repeat=np.nan,
                len_median=float(np.median(lengths)), len_p90=float(np.quantile(lengths, 0.9)))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cells', type=Path, nargs='*', default=[])
    ap.add_argument('--generated', type=Path)
    ap.add_argument('--real-steps', type=Path)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args(argv)
    if args.output.exists():
        print(f'{args.output} exists; refusing to overwrite', file=sys.stderr)
        return 1
    rows, cells = [], []
    for d in args.cells:
        if (d / 'points.csv.gz').exists():
            cells.append(load_cell(d))
            rows += cell_rows(cells[-1])
    # Directed sessions do not depend on the share except through sampling, so each profile
    # and arm is also analysed with its shares pooled (share NaN; units keep their share).
    pooled = {}
    for c in cells:
        pooled.setdefault((c.profile.iloc[0], c.arm.iloc[0], c.rationality.iloc[0],
                           c.dials.iloc[0] if 'dials' in c else 'off'), []).append(
            c.assign(unit=c.share.astype(str) + ':' + c.unit))
    for cs in pooled.values():
        if len(cs) > 1:
            rows += cell_rows(pd.concat(cs, ignore_index=True).assign(share=np.nan))
    rows += trend_rows(cells)
    rows += contrast_rows(cells)
    args.output.mkdir(parents=True)
    out = pd.DataFrame(rows)
    out.to_csv(args.output / 'cells.csv', index=False)
    if args.generated is not None and args.real_steps is not None:
        g = grounding(args.generated, args.real_steps)
        g.to_csv(args.output / 'grounding.csv', index=False)
        print(g.round(3).to_string(index=False))
    if len(out):
        print(out.round(3).to_string(index=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
