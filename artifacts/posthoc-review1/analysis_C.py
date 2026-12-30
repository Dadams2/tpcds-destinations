"""C. Goal switching in time order (run 4, behaviour dials, seeds 200-209).

Order of events inside one step t >= 1 of a dial session (process_sim.ProcessAnalyst._run_dials;
step 0 is the start state, before any action):
  1. an anomaly at the current display may be adopted (alpha cells only; recorded as a goal
     change at t - 1, i.e. before step t's action);
  2. step t's action is drawn and chosen under the goal active at that moment (`target`);
  3. arrival at the active goal is checked (the session ends there if it arrived);
  4. gain, stop rule, budget;
  5. the goal switch is drawn (SwitchingGoal.after_step, probability gamma); a new goal is
     recorded as `(t, new)`: active AFTER step t. Step t's action was generated under the old goal.
run._dial_session.active(L) returns the last goal change with t <= L, so a prefix that has
observed steps 0..L is scored (`hit_active`) against the goal active after step L, switch included.

So with t0 = the step after which the scored goal became active (0 for the initial goal),
k = L - t0 = the number of observed actions generated under the scored goal.
k = 0: the goal switched right after the last observed step; no observed action was generated
under the scored goal. k = 1: exactly one observed action was. (An initial goal has k = L >= 1 on
every scored prefix, because scoring needs observed >= 1; its start state is observed at L = 0.)

The stored per-prefix `goal` column is that active goal. A goal change between prefix L - 1 and L
is a switch drawn after step L. A switch always draws a plant other than the one held, so
consecutive spells differ and every switch is visible; the script checks that the number of
changes equals the stored `n_switches` in every session.

Scored prefixes are gp_eval's: observed >= 1, end - observed >= 2 (end = arrival, else last
step), `hit_active` defined. Baseline: the `off` cell (no dials, so no session has a switch;
k = L).

Outputs: C_by_k.csv, C_by_k_spell_type.csv, C_k0_share.csv, C.md.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C

ARM = {'shallow-2': 'two to go', 'shallow-1': 'one to go'}
CELLS = ['off', 'g0.1U', 'g0.25U', 'g0.65U', 'g1.0U', 'g0.25R', 'g1.0R']
NAME = {'off': 'off (no switch)', 'g0.1U': 'gamma .1 U', 'g0.25U': 'gamma .25 U', 'g0.65U': 'gamma .65 U',
        'g1.0U': 'gamma 1 U', 'g0.25R': 'gamma .25 R', 'g1.0R': 'gamma 1 R'}
METHODS = ['goal_recog', 'insight_global', 'attention_belief']
BINS = ['0', '1', '2', '3', '4', '5+']

p4 = C.load_gp_run(C.RUN4, 'run4')
p4 = p4[p4.dials.isin(CELLS) & p4.method.isin(METHODS)].copy()
p4['goal'] = p4.goal.astype(str)
rows, rows_type, shares, checks = [], [], [], []


def cluster_boot(hit: np.ndarray, n: np.ndarray) -> tuple[float, float, int]:
    """Session-clustered bootstrap of a prefix-level mean: resample the cell's sessions (those
    with a scored prefix) with replacement, 2,000 times, seed 0; statistic = hits / prefixes in the bin."""
    rng = np.random.default_rng(C.BOOT_SEED)
    idx = rng.integers(len(n), size=(C.BOOT, len(n)))
    with np.errstate(invalid='ignore', divide='ignore'):
        v = hit[idx].sum(1) / n[idx].sum(1)
    if np.isnan(v).all():
        return np.nan, np.nan, C.BOOT
    lo, hi = np.nanquantile(v, [0.025, 0.975])
    return float(lo), float(hi), int(np.isnan(v).sum())


for (arm, dial), g in p4.groupby(['arm', 'dials'], observed=True):
    base = g[g.method == 'goal_recog'].sort_values(['unit', 'observed'])
    base = base[base.goal != ''].copy()  # prefixes with an active goal (directed sessions in these cells)
    new = (base.goal != base.groupby('unit').goal.shift()).astype(int)  # first row of each unit counts as a new spell
    base['spell'] = new.groupby(base.unit).cumsum()
    base['t0'] = base.groupby(['unit', 'spell'])['observed'].transform('min')
    base['k'] = base.observed - base.t0
    # every stored prefix is there, and the changes are the session's switches
    per = base.groupby('unit').agg(changes=('spell', 'max'), n_obs=('observed', 'size'), last=('observed', 'max'),
                                   first=('observed', 'min'),
                                   switches=('n_switches', 'first') if 'n_switches' in base else ('spell', 'max'))
    assert (per.n_obs == per['last'] + 1).all() and (per['first'] == 0).all(), (arm, dial)
    if dial != 'off':
        mism = int((per.changes - 1 != per.switches).sum())
    else:
        mism = int((per.changes != 1).sum())
    checks.append(dict(arm=ARM[arm], cell=NAME[dial], goal_sessions=len(per),
                       sessions_where_changes_differ_from_n_switches=mism,
                       switches_total=int((per.changes - 1).sum()), spells_total=int(per.changes.sum())))
    base['spell_len'] = base.groupby(['unit', 'spell']).k.transform('max')  # largest k among stored prefixes
    base['bin'] = np.where(base.k >= 5, '5+', base.k.astype(str))
    base['spell_type'] = np.where(base.spell == 1, 'initial goal', 'after a switch')
    keys = base[['unit', 'observed', 'k', 'bin', 'spell', 'spell_len', 'spell_type']]
    w = C.window(g).dropna(subset=['hit_active']).merge(keys, on=['unit', 'observed'], how='inner')
    scored = w[w.method == 'goal_recog']
    units = np.sort(scored.unit.unique())
    total = len(scored)
    shares.append(dict(arm=ARM[arm], cell=NAME[dial], scored_prefixes=total,
                       k0_prefixes=int((scored.k == 0).sum()), k0_share=float((scored.k == 0).mean()),
                       k_le_1_share=float((scored.k <= 1).mean()), sessions=len(units)))

    def table(sub_w, sub_base, extra):
        out = []
        for b in BINS:
            kmin = 5 if b == '5+' else int(b)
            wb = sub_w[sub_w.bin == b]
            sb = wb[wb.method == 'goal_recog']
            if dial == 'off' and b == '0':
                continue  # no scored prefix can have k = 0 without a switch
            row = dict(arm=ARM[arm], cell=NAME[dial], **extra, k=b, scored_prefixes=len(sb),
                       sessions=int(sb.unit.nunique()),
                       spells_with_scored_prefix=int(sb.drop_duplicates(['unit', 'spell']).shape[0]),
                       spells_lasting_at_least_k=int(sub_base[sub_base.spell_len >= kmin]
                                                     .drop_duplicates(['unit', 'spell']).shape[0]))
            for m in METHODS:
                row[m] = float(wb[wb.method == m].hit_active.mean()) if len(sb) else np.nan
            hit = sb.groupby('unit').hit_active.sum().reindex(units, fill_value=0.0).to_numpy()
            n = sb.groupby('unit').size().reindex(units, fill_value=0).to_numpy(dtype=float)
            row['goal_recog_lo'], row['goal_recog_hi'], row['boot_undefined'] = cluster_boot(hit, n) if len(sb) \
                else (np.nan, np.nan, C.BOOT)
            out.append(row)
        return out
    rows += table(w, base, {})
    for st in ('initial goal', 'after a switch'):
        if dial == 'off' and st == 'after a switch':
            continue
        rows_type += table(w[w.spell_type == st], base[base.spell_type == st], dict(spell_type=st))

order = {NAME[c]: i for i, c in enumerate(CELLS)}
srt = lambda d: d.assign(_a=d.arm.map({'two to go': 0, 'one to go': 1}), _c=d.cell.map(order)) \
    .sort_values(['_a', '_c'], kind='stable').drop(columns=['_a', '_c'])
out, out_t, sh, ck = srt(pd.DataFrame(rows)), srt(pd.DataFrame(rows_type)), srt(pd.DataFrame(shares)), \
    srt(pd.DataFrame(checks))
out.to_csv(C.HERE / 'C_by_k.csv', index=False)
out_t.to_csv(C.HERE / 'C_by_k_spell_type.csv', index=False)
sh.to_csv(C.HERE / 'C_k0_share.csv', index=False)
ck.to_csv(C.HERE / 'C_checks.csv', index=False)
assert (ck.sessions_where_changes_differ_from_n_switches == 0).all(), ck


def fmt(t):
    t = t[t.scored_prefixes > 0]  # the CSVs keep the empty bins
    return pd.DataFrame({
        'cell': t.cell, **({'spell': t.spell_type} if 'spell_type' in t else {}), 'k': t.k,
        'scored prefixes': t.scored_prefixes, 'sessions': t.sessions,
        'spells scored': t.spells_with_scored_prefix, 'spells lasting >= k': t.spells_lasting_at_least_k,
        'goal_recog [95% CI]': [('' if np.isnan(a) else f'{a:.3f} [{b:.3f}, {c:.3f}]')
                                for a, b, c in zip(t.goal_recog, t.goal_recog_lo, t.goal_recog_hi)],
        'insight_global': t.insight_global, 'attention_belief': t.attention_belief})


md = ['Bins with no scored prefix are left out of the tables below (at gamma 1 every scored prefix has k = 0; '
      'an initial goal never has k = 0). "spells scored" = distinct goal spells with a scored prefix in the bin; '
      '"spells lasting >= k" = distinct goal spells whose stored prefixes reach that k, scored or not. '
      'The interval is a session-clustered bootstrap (2,000 resamples of the cell\'s scored sessions, seed 0).\n',
      'Share of scored prefixes with k = 0 (and k <= 1):\n', C.md_table(sh, floatfmt='{:.3f}') + '\n']
for arm in ('two to go', 'one to go'):
    md += [f'**{arm}**: hit@5 against the active goal by k (prefix-level means)\n',
           C.md_table(fmt(out[out.arm == arm]), floatfmt='{:.3f}') + '\n']
for arm in ('two to go', 'one to go'):
    md += [f'**{arm}**, split by whether the scored goal is the session\'s initial goal or one adopted by a switch\n',
           C.md_table(fmt(out_t[out_t.arm == arm]), floatfmt='{:.3f}') + '\n']
md += ['Consistency check (goal changes seen in the stored prefixes against the stored `n_switches`):\n',
       C.md_table(ck) + '\n']
(C.HERE / 'C.md').write_text('\n'.join(md))
print('\n'.join(md))
