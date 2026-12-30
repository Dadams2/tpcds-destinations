import numpy as np
import pandas as pd

from tpcds_destinations.gp_eval import directed_scores, paired, undirected_scores


def _points():
    rows = []
    # directed session a: arrives at step 4 -> prefixes 1, 2 count (end - observed >= 2)
    for L in range(4):
        rows.append(dict(unit='a', kind='structural', arrived=True, arrival=4, n_steps=4, observed=L,
                         method='goal_recog', hitk=L >= 2, n_cands=5))
    # directed session b: never arrives, 5 steps -> prefixes 1..3 count
    for L in range(6):
        rows.append(dict(unit='b', kind='structural', arrived=False, arrival=-1, n_steps=5, observed=L,
                         method='goal_recog', hitk=L == 1, n_cands=5))
    # undirected session c
    for L in range(3):
        rows.append(dict(unit='c', kind='null', arrived=False, arrival=-1, n_steps=2, observed=L,
                         method='goal_recog', hitk=L == 2, n_cands=0 if L == 1 else 5))
    return pd.DataFrame(rows)


def test_directed_prefixes_end_two_steps_before_arrival_or_the_last_step():
    s = directed_scores(_points())['goal_recog']
    assert s['a'] == 0.5 and np.isclose(s['b'], 1 / 3) and 'c' not in s


def test_undirected_false_destinations_and_answers():
    fd, ans = undirected_scores(_points())
    assert fd.loc['c', 'goal_recog'] == 0.5 and ans.loc['c', 'goal_recog'] == 0.5


def test_paired_difference_and_interval():
    x, y = pd.Series([1.0, 1.0, 0.0]), pd.Series([0.0, 0.0, 0.0])
    m, lo, hi, n = paired(x, y)
    assert np.isclose(m, 2 / 3) and 0 <= lo <= m <= hi <= 1 and n == 3


def test_trend_over_betas_contrasts_the_largest_and_smallest():
    from tpcds_destinations.gp_eval import trend_rows

    def cell(beta, gr):  # one prefix per directed session; goal_recog hits in the first `gr` of 10
        rows = []
        for u in range(10):
            for m, hit in (('goal_recog', u < gr), ('insight_global', u < 2), ('insight_generic', False)):
                rows.append(dict(unit=str(u), kind='structural', arrived=False, arrival=-1, n_steps=4, observed=1,
                                 method=m, hitk=hit, n_cands=5))
        return pd.DataFrame(rows).assign(profile='p', arm='shallow-2', share=0.5, rationality=beta)
    cells = [cell('0.0', 2), cell('1.0', 4), cell('inf', 8), cell('label', 9)]
    rows = {(r['measure'], r['method']): r for r in trend_rows(cells)}
    c = rows[('beta_contrast', 'goal_recog - insight_global')]
    assert np.isclose(c['value'], 0.6) and c['lo'] > 0 and c['betas'] == '0.0 1.0 inf'
    assert np.isclose(rows[('beta_slope', 'goal_recog - insight_global')]['value'], 0.3)


def test_dial_scores_use_the_active_goal_and_switch_lags():
    from tpcds_destinations.gp_eval import goal_scores, switch_lags
    rows = []
    # session d: goal A for prefixes 0-2, goal B from prefix 3; 8 steps, never arrives -> window 1..6
    for L in range(9):
        goal = 'A' if L < 3 else 'B'
        rows.append(dict(unit='d', kind='structural', arrived=False, arrival=-1, n_steps=8, observed=L,
                         method='goal_recog', goal=goal, hit_active=float(L in (1, 5, 6)),
                         hit_final=float(L >= 5), hit_any=float(L in (1, 5, 6)), hit_sat=np.nan))
    # session e: undirected until an adoption at prefix 2
    for L in range(6):
        rows.append(dict(unit='e', kind='null', arrived=False, arrival=-1, n_steps=6, observed=L,
                         method='goal_recog', goal='' if L < 2 else 'C', hit_active=np.nan if L < 2 else 1.0,
                         hit_final=float(L >= 2), hit_any=float(L >= 2), hit_sat=np.nan))
    p = pd.DataFrame(rows)
    a = goal_scores(p, 'hit_active')['goal_recog']
    assert np.isclose(a['d'], 3 / 6) and np.isclose(a['e'], 1.0)  # e: prefixes 2..4 have a goal
    assert np.isclose(goal_scores(p, 'hit_final')['goal_recog']['d'], 2 / 6)
    lags = switch_lags(p).set_index('unit')
    assert lags.loc['d', 'lag'] == 2 and lags.loc['d', 'named'] == 1.0  # B named at 5, two after the change at 3
    assert 'e' not in lags.index  # an adoption from no goal is not a switch between goals


def test_dial_contrasts_pair_sessions_across_cells():
    from tpcds_destinations.gp_eval import contrast_rows
    def cell(dials, gr, arrived=None):
        rows = []
        for u in range(6):
            for L in range(5):
                for m, h in (('goal_recog', gr[u]), ('insight_global', 0.0)):
                    rows.append(dict(unit=str(u), kind='structural', arrived=False, arrival=-1, n_steps=8,
                                     observed=L, method=m, hit_active=h))
        p = pd.DataFrame(rows).assign(profile='x', arm='shallow-2', share=0.5, rationality='3.87', dials=dials)
        if arrived is not None:
            p['arrived'] = p.unit.astype(int).map(lambda u: arrived[u])
        return p
    rows = contrast_rows([cell('off', [1, 1, 1, 0, 0, 0]), cell('g1.0U', [0, 0, 0, 0, 0, 0]),
                          cell('green:b0=5,g=0', [0] * 6, [False] * 6),
                          cell('green:b0=5,g=3', [0] * 6, [True, True, False, False, False, False])])
    d = {(r['dials'], r['measure']): r for r in rows if r['method'] in ('goal_recog - insight_global', 'vs green:b0=5,g=0')}
    assert np.isclose(d[('g1.0U', 'dial_contrast')]['value'], -0.5) and d[('g1.0U', 'dial_contrast')]['n'] == 6
    assert np.isclose(d[('green:b0=5,g=3', 'arrival_contrast')]['value'], 2 / 6)
