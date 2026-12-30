"""Tables for summary.md from analysis/cells.csv and analysis/grounding.csv (dials dev sweep)."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

A = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'analysis'
c = pd.read_csv(A / 'cells.csv', keep_default_na=False, na_values=[''])
c = c[c.share.notna() & c.sessions.notna()]
c['method'] = c.method.fillna('')
c['rationality'] = c.rationality.map(lambda r: repr(float(r)) if r != 'label' else r)
g = pd.read_csv(A / 'grounding.csv', keep_default_na=False, na_values=['']) if (A / 'grounding.csv').exists() else None
KEY = ['profile', 'arm', 'rationality', 'dials']
ORDER = ['off', 'g0.1U', 'g0.25U', 'g0.65U', 'g1.0U', 'g0.1R', 'g0.25R', 'g0.65R', 'g1.0R', 'a0.5', 'a1.0']
METHODS = ['goal_recog', 'insight_global', 'attention_belief', 'insight_generic', 'predicate_relax', 'current']


def order_key(d):
    if d in ORDER:
        return (ORDER.index(d), d)
    for i, p in enumerate(('aspiration', 'frustration', 'mvt', 'cutoff', 'green')):
        if d.startswith(p):
            return (20 + i + (0.5 if 'g=3' in d else 0), d)
    return (99, d)


def val(sub, measure, method=''):
    r = sub[(sub.measure == measure) & (sub.method == method)]
    return r.iloc[0] if len(r) else None


def fmt(r, ci=False):
    if r is None or pd.isna(r.value):
        return ''
    if ci:
        return f'{r.value:+.2f} [{r.lo:+.2f}, {r.hi:+.2f}]'
    return f'{r.value:.2f}'


rows = []
for key, sub in c.groupby(KEY):
    d = dict(zip(KEY, key))
    d['hit_active'] = {m: val(sub, 'hit_active', m) for m in METHODS}
    out = dict(d)
    for m in ('goal_recog', 'insight_global', 'attention_belief'):
        out[f'act {m}'] = fmt(d['hit_active'][m])
    out['GR-IG'] = fmt(val(sub, 'hit_active_diff', 'goal_recog - insight_global'), True)
    out['GR-AB'] = fmt(val(sub, 'hit_active_diff', 'goal_recog - attention_belief'), True)
    for m in ('hit_final', 'hit_any'):
        out[f'{m[4:]} GR'] = fmt(val(sub, m, 'goal_recog'))
        out[f'{m[4:]} GR-IG'] = fmt(val(sub, f'{m}_diff', 'goal_recog - insight_global'), True)
    best = {m: r.value for m, r in d['hit_active'].items() if r is not None and not pd.isna(r.value)}
    out['best'] = max(best, key=best.get) if best else ''
    for m in ('goal_recog', 'insight_global', 'attention_belief'):
        out[f'lag {m}'] = fmt(val(sub, 'switch_lag', m))
        out[f'named {m}'] = fmt(val(sub, 'switch_named', m))
    out['sat GR'] = fmt(val(sub, 'hit_sat', 'goal_recog'))
    out['sat IG'] = fmt(val(sub, 'hit_sat', 'insight_global'))
    for m in ('adopted', 'adopted_undirected', 'satisfied', 'switches', 'noticed', 'mean_steps'):
        out[m] = fmt(val(sub, m))
    out['arrived'] = f'{sub.arrived.iloc[0]:.2f}'
    out['n'] = int(sub.directed.iloc[0])
    sep = val(sub, 'separation_auc', 'goal_recog')
    out['sep AUC'] = fmt(sep)
    rows.append(out)
t = pd.DataFrame(rows)
t['_o'] = t.dials.map(order_key)
t = t.sort_values(['profile', 'arm', 'rationality', '_o']).drop(columns='_o')
if g is not None:
    gg = g.assign(rationality=g.rationality.map(lambda r: repr(float(r)) if r != 'label' else r))
    t = t.merge(gg[['profile', 'arm', 'rationality', 'dials', 'mix_tv', 'len_ks', 'len_median_gp', 'arrived']]
                .rename(columns={'arrived': 'gen_arrived'}), on=KEY, how='left')


def md(df):
    cols = list(df.columns)
    lines = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for _, r in df.iterrows():
        lines.append('| ' + ' | '.join('' if pd.isna(v) else (f'{v:.2f}' if isinstance(v, float) else str(v))
                                       for v in r) + ' |')
    return '\n'.join(lines)


t.to_csv(A / 'summary_table.csv', index=False)
sections = []
for (profile, arm, beta), sub in t.groupby(['profile', 'arm', 'rationality'], sort=False):
    sections.append(f'### {profile}, {arm}, beta {beta}\n')
    sections.append('hit@5 against the active goal (primary), goal_recog minus a reference with 95% paired '
                    'session-bootstrap CI, and the final/any-goal versions:\n')
    sections.append(md(sub[['dials', 'n', 'act goal_recog', 'act insight_global', 'act attention_belief', 'GR-IG',
                            'GR-AB', 'final GR', 'final GR-IG', 'any GR', 'best']]))
    sections.append('\nSessions: switch lag (named share), accepted-state hit, rates, length, arrival, drift:\n')
    cols = ['dials', 'lag goal_recog', 'named goal_recog', 'lag insight_global', 'named insight_global',
            'lag attention_belief', 'named attention_belief', 'sat GR', 'sat IG', 'switches', 'noticed', 'adopted',
            'adopted_undirected', 'satisfied', 'mean_steps', 'arrived', 'sep AUC']
    if 'mix_tv' in sub:
        cols += ['mix_tv', 'len_ks', 'gen_arrived']
    sections.append(md(sub[cols]))
    sections.append('')
Path(A / 'tables.md').write_text('\n'.join(sections) + '\n')
print('\n'.join(sections))
