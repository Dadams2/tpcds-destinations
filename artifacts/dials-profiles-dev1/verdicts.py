"""Verdicts for H11-H15 of search-paper tpcds-dials-profiles-prereg.md (frozen 717fb81), read from an analysis
cells.csv. The rules are copied from the frozen text; this script only applies them. Written and committed before
the held-out run finished.

usage: python artifacts/dials-profiles-dev1/verdicts.py artifacts/<run>/analysis/cells.csv
"""
import csv
import sys

IG, AB = 'goal_recog - insight_global', 'goal_recog - attention_belief'
G1 = 'g1.0U'
STOPS = {'aspiration': 'aspiration:a0=0.8,delta=0.018', 'frustration': 'frustration:k=5', 'mvt': 'mvt:w=3',
         'cutoff': 'cutoff:c=0.325'}
CELLS = [('a', 'esw', 'shallow-2'), ('b', 'esw', 'shallow-1'), ('c', 'sqlshare', 'shallow-2'),
         ('d', 'sqlshare', 'shallow-1')]
H11 = {'a': -0.32, 'b': -0.40, 'c': -0.10, 'd': -0.45}
H15 = [('a', 'esw', 'shallow-2', 'frustration', -0.13), ('b', 'esw', 'shallow-2', 'mvt', -0.16),
       ('c', 'esw', 'shallow-1', 'mvt', -0.08), ('d', 'esw', 'shallow-2', 'cutoff', +0.07),
       ('e', 'sqlshare', 'shallow-2', 'aspiration', +0.06), ('f', 'sqlshare', 'shallow-2', 'cutoff', +0.08)]
MARGIN = 0.10

rows = list(csv.DictReader(open(sys.argv[1])))


def get(profile, arm, dials, measure, method):
    hit = [r for r in rows if (r['profile'], r['arm'], r['dials'], r['measure'], r['method'])
           == (profile, arm, dials, measure, method)]
    assert len(hit) == 1, (profile, arm, dials, measure, method, len(hit))
    r = hit[0]
    return float(r['value']), (float(r['lo']) if r['lo'] else None), (float(r['hi']) if r['hi'] else None), r['n']


def best(profile, arm, dials):
    hits = {r['method']: float(r['value']) for r in rows
            if (r['profile'], r['arm'], r['dials'], r['measure']) == (profile, arm, dials, 'hit_active')}
    assert len(hits) == 7, (profile, arm, dials, sorted(hits))
    top = max(hits.values())
    return sorted(m for m, v in hits.items() if v == top)


def show(v, lo, hi):
    return f'{v:+.3f} [{lo:+.3f}, {hi:+.3f}]'


out = []
for k, p, a in CELLS:  # H11: gamma 1 U contrast (GR - IG) <= threshold, upper bound < 0
    v, lo, hi, n = get(p, a, G1, 'dial_contrast', IG)
    out.append((f'H11{k}', f'{p} {a}: contrast {show(v, lo, hi)} n={n}, threshold {H11[k]:+.2f}', v <= H11[k] and hi < 0))
for k, p, a in CELLS:  # H12: d (GR - IG) at gamma 1 U <= 0, upper bound < 0
    v, lo, hi, n = get(p, a, G1, 'hit_active_diff', IG)
    out.append((f'H12{k}', f'{p} {a}: d {show(v, lo, hi)} n={n}', v <= 0 and hi < 0))
for k, p, a in CELLS:  # H13: best method in each stop cell equals best in off
    off = best(p, a, 'off')
    per = {name: best(p, a, d) for name, d in STOPS.items()}
    out.append((f'H13{k}', f'{p} {a}: off {"/".join(off)}; ' + ', '.join(f'{n_} {"/".join(b)}' for n_, b in per.items()),
                all(b == off for b in per.values())))
for k, p, a in CELLS:  # H14: all four stop contrasts (GR - AB) have their 95% CI inside +/- margin
    per = {name: get(p, a, d, 'dial_contrast', AB) for name, d in STOPS.items()}
    inside = {name: (-MARGIN < lo and hi < MARGIN) for name, (v, lo, hi, n) in per.items()}
    out.append((f'H14{k}', f'{p} {a}: ' + '; '.join(
        f'{name} {show(*per[name][:3])} {"inside" if inside[name] else "OUTSIDE"}' for name in STOPS), all(inside.values())))
h15 = []
for k, p, a, name, thr in H15:  # H15: directional stop contrasts (GR - AB)
    v, lo, hi, n = get(p, a, STOPS[name], 'dial_contrast', AB)
    ok = (v <= thr and hi < 0) if thr < 0 else (v >= thr and lo > 0)
    h15.append(ok)
    out.append((f'H15{k}', f'{p} {a} {name}: contrast {show(v, lo, hi)} n={n}, threshold {thr:+.2f}', ok))

for rule, text, ok in out:
    print(f'{rule}  {"PASS" if ok else "FAIL"}  {text}')
print(f'H15 composite (at least five of six): {"holds" if sum(h15) >= 5 else "does not hold"} ({sum(h15)} of 6)')
