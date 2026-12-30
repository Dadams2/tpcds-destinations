"""Apply the peers ablation's decision rules (search-paper tpcds-peers-prereg.md) to an analysis directory.

    python artifacts/peers-dev1/verdicts.py artifacts/peers-dev1/analysis

Reads pairs.csv (analyze.py), goal shares pooled. Every difference is paired by session, with the
95% session-bootstrap interval [lo, hi] of `gp_eval.paired`. A rule is one or more checks and
passes when all of them do. Check forms:

- `lead`: a - b >= threshold and lo > 0 (the profile experiment's form, tpcds-gp-prereg.md);
- `below`: hi < threshold (the difference is shown to be less than the threshold);
- `lower`: a - b <= threshold and hi < 0.

`kind` is 'goal' (hit@5 on sessions with a goal) or 'nogoal' (false-destination rate on sessions
without one). P6 is a count: the number of the ten profile x arm cells where the 95% interval of
goal_recog - goal_recog_nopeers (hit@5) lies below 0. Prints a markdown table; goal_recog's own
leads on the same sessions (no verdict) follow it.
"""
from pathlib import Path
import sys

import pandas as pd

GR, NP = 'goal_recog', 'goal_recog_nopeers'
IG, AB = 'insight_global', 'attention_belief'
PROFILES = ['esw', 'sqlshare', 'rda', 'trivago', 'react_ida']
MARGIN = 0.02
COUNT = 7  # P6
# id, what it says, checks: (profile, arm, kind, a, b, form, threshold)
RULES = [
    ('P1', 'ESW, two to go: the lead over mining with roles holds without the endpoints (H1a\'s threshold)',
     [('esw', 'shallow-2', 'goal', NP, IG, 'lead', 0.12)]),
    ('P2', 'ESW, one to go: the lead over the local heuristic holds without the endpoints (H2a\'s threshold)',
     [('esw', 'shallow-1', 'goal', NP, AB, 'lead', 0.15)]),
    ('P3', 'RDA, one to go: the lead over the local heuristic holds without the endpoints (H2b\'s threshold)',
     [('rda', 'shallow-1', 'goal', NP, AB, 'lead', 0.10)]),
    ('P4', 'in the three cells of P1-P3 the endpoints add less than 0.02 to hit@5',
     [('esw', 'shallow-2', 'goal', GR, NP, 'below', MARGIN), ('esw', 'shallow-1', 'goal', GR, NP, 'below', MARGIN),
      ('rda', 'shallow-1', 'goal', GR, NP, 'below', MARGIN)]),
    ('P5', 'ESW, one to go: the endpoints lower hit@5', [('esw', 'shallow-1', 'goal', GR, NP, 'lower', -0.02)]),
    ('P6', None, None),
    ('P7', 'two to go, sessions without a goal: the endpoints lower the false-destination rate, in each profile',
     [(p, 'shallow-2', 'nogoal', GR, NP, 'lower', -0.02) for p in PROFILES]),
    ('P8', 'two to go, sessions without a goal: without the endpoints goal recognition still names fewer false '
     'destinations than mining with roles, in each profile (H4\'s threshold)',
     [(p, 'shallow-2', 'nogoal', NP, IG, 'lower', -0.20) for p in PROFILES]),
]
# goal_recog's own leads on the same sessions (no verdict): they tell a failed P1-P3 that is the
# seeds' from one that is the endpoints'.
COMPANIONS = [('esw', 'shallow-2', IG, 0.12), ('esw', 'shallow-1', AB, 0.15), ('rda', 'shallow-1', AB, 0.10),
              ('trivago', 'shallow-1', AB, 0.13), ('sqlshare', 'shallow-2', IG, 0.04), ('sqlshare', 'shallow-1', AB, 0.03)]
FORM = {'lead': '`{a}` - `{b}` >= {thr:+.2f}, lower bound > 0', 'below': '`{a}` - `{b}`: upper bound < {thr:+.2f}',
        'lower': '`{a}` - `{b}` <= {thr:+.2f}, upper bound < 0'}
OK = {'lead': lambda r, thr: r['diff'] >= thr and r.lo > 0, 'below': lambda r, thr: r.hi < thr,
      'lower': lambda r, thr: r['diff'] <= thr and r.hi < 0}


def text(r) -> str:
    return (f'{r.mean_a:.3f} vs {r.mean_b:.3f}, {r["diff"]:+.3f} [{r.lo:+.3f}, {r.hi:+.3f}], seed-level '
            f'[{r.seed_lo:+.3f}, {r.seed_hi:+.3f}], n = {int(r.n)}, seeds +/-: {int(r.seeds_pos)}/{int(r.seeds_neg)}')


def main(argv=None) -> int:
    analysis = Path((argv or sys.argv[1:])[0])
    pairs = pd.read_csv(analysis / 'pairs.csv', dtype={'share': str})
    pairs = pairs[pairs.share == 'pooled'].set_index(['profile', 'arm', 'kind', 'a', 'b'])
    lines = ['| # | Rule | Result | Verdict |', '|---|---|---|---|']
    for rid, what, checks in RULES:
        if rid == 'P6':
            cells = [(p, arm) for p in PROFILES for arm in ('shallow-2', 'shallow-1')]
            have = [c for c in cells if (*c, 'goal', GR, NP) in pairs.index]
            neg = [c for c in have if pairs.loc[(*c, 'goal', GR, NP)].hi < 0]
            pos = [c for c in have if pairs.loc[(*c, 'goal', GR, NP)].lo > 0]
            verdict = 'no verdict' if len(have) < len(cells) else ('pass' if len(neg) >= COUNT else 'fail')
            lines.append(f'| P6 | the 95% interval of `{GR}` - `{NP}` (hit@5) lies below 0 in at least {COUNT} of the ten '
                         f'profile x arm cells (the endpoints lower hit@5 across profiles) | below 0 in {len(neg)} of '
                         f'{len(have)}; above 0 in {len(pos)}: ' + ', '.join(f'{p} {a}' for p, a in pos) + f' | **{verdict}** |')
            continue
        rule = '; '.join(sorted({FORM[f].format(a=a, b=b, thr=thr) for *_, a, b, f, thr in checks}))
        results, oks = [], []
        for profile, arm, kind, a, b, form, thr in checks:
            k = (profile, arm, kind, a, b)
            if k not in pairs.index:
                results.append(f'{profile} {arm}: missing')
                oks.append(None)
                continue
            r = pairs.loc[k]
            oks.append(bool(OK[form](r, thr)))
            results.append((f'{profile} {arm}: ' if len(checks) > 1 else '') + text(r))
        verdict = 'no verdict' if None in oks else ('pass' if all(oks) else 'fail')
        lines.append(f'| {rid} | {rule} ({what}) | ' + '<br>'.join(results) + f' | **{verdict}** |')
    lines += ['', '`goal_recog`\'s own leads on the same sessions (no verdict; the threshold is the profile experiment\'s):', '',
              '| Profile | Arm | Against | Threshold | goal_recog | goal_recog_nopeers |', '|---|---|---|---|---|---|']
    for profile, arm, ref, thr in COMPANIONS:
        cells = []
        for m in (GR, NP):
            k = (profile, arm, 'goal', m, ref)
            if k in pairs.index:
                r = pairs.loc[k]
                cells.append(f'{r["diff"]:+.3f} [{r.lo:+.3f}, {r.hi:+.3f}], n = {int(r.n)}')
            else:
                cells.append('missing')
        lines.append(f'| {profile} | {arm} | {ref} | {thr:+.2f} | {cells[0]} | {cells[1]} |')
    print('\n'.join(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main())
