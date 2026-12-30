"""Tables for the dials-on-fitted-profiles runs, from analysis/cells.csv and analysis/grounding.csv.

    python artifacts/dials-profiles-dev1/summarize.py <analysis dir>

Writes <analysis dir>/summary_table.csv (one row per profile, arm and setting, with estimates, interval
bounds and bootstrap SEs = (hi - lo) / 3.92) and <analysis dir>/tables.md, and prints the tables.
"""
import sys
from pathlib import Path

import pandas as pd

A = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'analysis'
c = pd.read_csv(A / 'cells.csv', keep_default_na=False, na_values=[''])
c['method'] = c.method.fillna('')
g = pd.read_csv(A / 'grounding.csv', keep_default_na=False, na_values=['']) if (A / 'grounding.csv').exists() else None
SETTINGS = {'off': 'off', 'g0.25U': 'γ .25 U', 'g0.65U': 'γ .65 U', 'g1.0U': 'γ 1 U', 'g0.25R': 'γ .25 R',
            'aspiration:a0=0.8,delta=0.018': 'aspiration .8/.018', 'frustration:k=5': 'frustration 5',
            'mvt:w=3': 'MVT 3', 'cutoff:c=0.325': 'cutoff .325'}
METHODS = ['goal_recog', 'insight_global', 'attention_belief', 'insight_generic', 'predicate_relax', 'current',
           'random']
SHORT = {'goal_recog': 'GR', 'insight_global': 'IG', 'attention_belief': 'AB', 'insight_generic': 'IGen',
         'predicate_relax': 'PR', 'current': 'cur', 'random': 'rand'}
REFS = ['insight_global', 'attention_belief']


def row(sub, measure, method=''):
    r = sub[(sub.measure == measure) & (sub.method == method)]
    return r.iloc[0] if len(r) else None


def num(r):
    return None if r is None or pd.isna(r.value) else float(r.value)


def ci(prefix, r):
    """value, lo, hi, se and n of a paired estimate, as columns."""
    if r is None or pd.isna(r.value):
        return {}
    return {prefix: r.value, f'{prefix}_lo': r.lo, f'{prefix}_hi': r.hi, f'{prefix}_se': (r.hi - r.lo) / 3.92,
            f'{prefix}_n': int(r.n)}


rows = []
cells = c[c.share.notna() & c.sessions.notna()]
contrasts = c[c.measure == 'dial_contrast']
for (profile, arm, dials), sub in cells.groupby(['profile', 'arm', 'dials']):
    out = dict(profile=profile, arm=arm, dials=dials, setting=SETTINGS.get(dials, dials),
               sessions=int(sub.sessions.iloc[0]), directed=int(sub.directed.iloc[0]),
               arrived=float(sub.arrived.iloc[0]))
    hits = {m: num(row(sub, 'hit_active', m)) for m in METHODS}
    out.update({f'hit_{SHORT[m]}': v for m, v in hits.items()})
    best = {m: v for m, v in hits.items() if v is not None}
    out['best'] = SHORT[max(best, key=best.get)] if best else ''
    for r in REFS:
        out.update(ci(f'd_{SHORT[r]}', row(sub, 'hit_active_diff', f'goal_recog - {r}')))
        k = contrasts[(contrasts.profile == profile) & (contrasts.arm == arm) & (contrasts.dials == dials)
                      & (contrasts.method == f'goal_recog - {r}')]
        out.update(ci(f'contrast_{SHORT[r]}', k.iloc[0] if len(k) else None))
    for m in ('mean_steps', 'switches', 'satisfied', 'end_arrival', 'end_satisfied', 'end_cap', 'end_length',
              'end_stop'):
        out[m] = num(row(sub, m))
    for m in ('goal_recog', 'attention_belief'):
        out[f'lag_{SHORT[m]}'] = num(row(sub, 'switch_lag', m))
        out[f'named_{SHORT[m]}'] = num(row(sub, 'switch_named', m))
    out['sep_auc'] = num(row(sub, 'separation_auc', 'goal_recog'))
    rows.append(out)
t = pd.DataFrame(rows)
order = list(SETTINGS)
t['_o'] = t.dials.map(lambda d: order.index(d) if d in order else 99)
t = t.sort_values(['profile', 'arm', '_o'], ascending=[True, False, True]).drop(columns='_o')
if g is not None and len(g):
    gg = g[['profile', 'arm', 'dials', 'arrived', 'mix_tv', 'len_ks', 'len_median_gp', 'steps_mean']].rename(
        columns={'arrived': 'gen_arrived', 'steps_mean': 'gen_steps_mean'}) if 'steps_mean' in g else \
        g[['profile', 'arm', 'dials', 'arrived', 'mix_tv', 'len_ks', 'len_median_gp']].rename(
            columns={'arrived': 'gen_arrived'})
    t = t.merge(gg, on=['profile', 'arm', 'dials'], how='left')
t.to_csv(A / 'summary_table.csv', index=False)


def f2(v, signed=False):
    if v is None or pd.isna(v):
        return ''
    s = f'{v:+.2f}' if signed else f'{v:.2f}'
    return s.replace('0.', '.', 1) if abs(v) < 1 else s


def est(r, p):
    if p not in r or pd.isna(r[p]):
        return ''
    return f"{f2(r[p], True)} [{f2(r[p + '_lo'], True)}, {f2(r[p + '_hi'], True)}]"


def md(header, lines):
    return '\n'.join(['| ' + ' | '.join(header) + ' |', '|' + '---|' * len(header)]
                     + ['| ' + ' | '.join(x) + ' |' for x in lines])


ARMS = {'shallow-2': 'two to go (shallow-2)', 'shallow-1': 'one to go (shallow-1)'}
sections = []
for (profile, arm), sub in t.groupby(['profile', 'arm'], sort=False):
    sections.append(f'### {profile}, {ARMS.get(arm, arm)}\n')
    sections.append('hit@5 against the active goal (`hit_active`); d = GR − reference, paired by session; contrast = '
                    'd(setting) − d(off), paired by session; 95% session-bootstrap intervals; n = sessions scored; '
                    'best = highest `hit_active` of the seven methods.\n')
    sections.append(md(['setting', 'n', 'GR', 'IG', 'AB', 'd GR−IG', 'd GR−AB', 'contrast GR−IG', 'contrast GR−AB',
                        'best'],
                       [[r.setting, str(int(r.d_IG_n)) if not pd.isna(r.get('d_IG_n')) else '', f2(r.hit_GR),
                         f2(r.hit_IG), f2(r.hit_AB), est(r, 'd_IG'), est(r, 'd_AB'), est(r, 'contrast_IG'),
                         est(r, 'contrast_AB'), r.best] for _, r in sub.iterrows()]))
    sections.append('\nSessions: mean steps (all sessions), directed arrival, goal switches per session, share '
                    'ended by the stop rule, switch lag / share of switches named (GR, AB), separation AUROC; '
                    'generated-only sessions: directed arrival, undirected action-mix TV and length KS against '
                    'the real log.\n')
    sections.append(md(['setting', 'steps', 'arrived', 'switches', 'satisfied', 'GR lag / named', 'AB lag / named',
                        'sep AUC', 'gen arrived', 'mix TV', 'len KS'],
                       [[r.setting, f'{r.mean_steps:.1f}', f2(r.arrived),
                         '' if pd.isna(r.switches) else f'{r.switches:.2f}', f2(r.satisfied),
                         '' if pd.isna(r.lag_GR) else f'{r.lag_GR:.1f} / {f2(r.named_GR)}',
                         '' if pd.isna(r.lag_AB) else f'{r.lag_AB:.1f} / {f2(r.named_AB)}', f2(r.sep_auc),
                         f2(r.get('gen_arrived')), f2(r.get('mix_tv')), f2(r.get('len_ks'))]
                        for _, r in sub.iterrows()]))
    sections.append('')
(A / 'tables.md').write_text('\n'.join(sections) + '\n')
print('\n'.join(sections))
