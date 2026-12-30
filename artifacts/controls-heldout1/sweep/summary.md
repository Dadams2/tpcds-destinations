# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- G1 beta=3.87: n=221 sessions; best trajectory goal_recog 0.40 vs best reference insight_global 0.13 (gap +0.27, p=8.17e-15); signal PASS
- GR: n=226 sessions; best trajectory goal_recog 0.35 vs best reference insight_global 0.13 (gap +0.22, p=1.38e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | GR |
|---|---|---|
| attention_belief | 0.30 | 0.25 |
| goal_recog | 0.68 | 0.52 |
| goal_recog_matched | 0.68 | 0.46 |
| insight_generic | 0.10 | 0.10 |
| insight_global | 0.13 | 0.13 |
| pool_overlap | 0.56 | 0.50 |
| pool_overlap@count:0 | 0.29 | 0.27 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=3.87 | GR |
|---|---|---|
| attention_belief | 0.82 | 0.96 |
| goal_recog | 0.87 | 0.94 |
| goal_recog_matched | 0.87 | 0.86 |
| insight_generic | 0.10 | 0.10 |
| insight_global | 0.13 | 0.13 |
| pool_overlap | 0.76 | 0.93 |
| pool_overlap@count:0 | 0.81 | 0.96 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | GR |
|---|---|---|
| attention_belief | 0.69 | 0.71 |
| goal_recog | 0.86 | 0.83 |
| goal_recog_matched | 0.86 | 0.76 |
| insight_generic | 0.27 | 0.27 |
| insight_global | 0.30 | 0.29 |
| pool_overlap | 0.75 | 0.78 |
| pool_overlap@count:0 | 0.68 | 0.72 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=3.87', 'attention_belief') | 0.07 | 0.15 | 0.20 | 0.31 | 0.59 |
| ('G1 beta=3.87', 'goal_recog') | 0.10 | 0.31 | 0.50 | 0.63 | 0.85 |
| ('G1 beta=3.87', 'goal_recog_matched') | 0.10 | 0.31 | 0.50 | 0.63 | 0.85 |
| ('G1 beta=3.87', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=3.87', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'pool_overlap') | 0.09 | 0.27 | 0.45 | 0.60 | 0.73 |
| ('G1 beta=3.87', 'pool_overlap@count:0') | 0.08 | 0.17 | 0.23 | 0.33 | 0.60 |
| ('GR', 'attention_belief') | 0.12 | 0.15 | 0.35 | 0.43 | 0.87 |
| ('GR', 'goal_recog') | 0.13 | 0.26 | 0.57 | 0.69 | 0.91 |
| ('GR', 'goal_recog_matched') | 0.14 | 0.22 | 0.49 | 0.61 | 0.81 |
| ('GR', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GR', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('GR', 'pool_overlap') | 0.12 | 0.26 | 0.57 | 0.70 | 0.90 |
| ('GR', 'pool_overlap@count:0') | 0.12 | 0.19 | 0.43 | 0.47 | 0.87 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.2, 0.4) | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|---|
| attention_belief | 0.00 | 0.07 | 0.13 | 0.17 |
| goal_recog | 0.00 | 0.43 | 0.42 | 0.42 |
| goal_recog_matched | 0.00 | 0.43 | 0.42 | 0.42 |
| insight_generic | 0.00 | 0.00 | 0.16 | 0.09 |
| insight_global | 0.00 | 0.00 | 0.19 | 0.12 |
| pool_overlap | 0.00 | 0.08 | 0.33 | 0.38 |
| pool_overlap@count:0 | 0.00 | 0.07 | 0.15 | 0.19 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2796.00 | 0.65 | 0.40 | 0.26 | 0.37 | 0.50 | 0.24 | 0.99 |
| goal_recog | 4232.00 | 0.27 | 0.84 | 0.27 | 0.74 | 0.60 | 0.46 | 1.00 |
| goal_recog_matched | 4232.00 | 0.29 | 0.87 | 0.24 | 0.69 | 0.75 | 0.43 | 1.00 |
| insight_generic | 4232.00 | 0.86 | 0.17 | 0.30 | 0.13 | 0.60 | 0.11 | 1.00 |
| insight_global | 4232.00 | 0.86 | 0.17 | 0.30 | 0.13 | 0.60 | 0.12 | 1.00 |
| pool_overlap | 4232.00 | 0.47 | 0.58 | 0.63 | 0.63 | 0.82 | 0.42 | 1.00 |
| pool_overlap@count:0 | 4232.00 | 0.73 | 0.40 | 0.53 | 0.28 | 0.87 | 0.18 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.36 | 0.55 |
| goal_recog | 0.18 | 0.38 | 0.44 |
| goal_recog_matched | 0.19 | 0.33 | 0.48 |
| insight_generic | 0.03 | 0.56 | 0.42 |
| insight_global | 0.03 | 0.80 | 0.17 |
| pool_overlap | 0.16 | 0.41 | 0.43 |
| pool_overlap@count:0 | 0.06 | 0.40 | 0.54 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| attention_belief | 0.25 | 221.00 | 0.37 | 2.53 | 0.39 |
| attention_belief | 0.50 | 221.00 | 0.68 | 4.72 | 1.00 |
| attention_belief | 1.00 | 221.00 | 0.89 | 6.20 | 3.80 |
| goal_recog | 0.25 | 221.00 | 0.61 | 4.79 | 0.23 |
| goal_recog | 0.50 | 221.00 | 0.83 | 6.48 | 1.14 |
| goal_recog | 1.00 | 221.00 | 0.91 | 7.39 | 5.65 |
| goal_recog_matched | 0.25 | 221.00 | 0.63 | 4.94 | 0.28 |
| goal_recog_matched | 0.50 | 221.00 | 0.78 | 6.18 | 0.71 |
| goal_recog_matched | 1.00 | 221.00 | 0.91 | 7.39 | 5.65 |
| insight_generic | 0.25 | 221.00 | 0.04 | 0.64 | 3.01 |
| insight_generic | 0.50 | 221.00 | 0.07 | 0.95 | 6.30 |
| insight_generic | 1.00 | 221.00 | 0.10 | 1.57 | 11.47 |
| insight_global | 0.25 | 221.00 | 0.04 | 0.64 | 3.01 |
| insight_global | 0.50 | 221.00 | 0.08 | 1.03 | 6.22 |
| insight_global | 1.00 | 221.00 | 0.13 | 1.76 | 11.28 |
| pool_overlap | 0.25 | 221.00 | 0.45 | 3.14 | 0.94 |
| pool_overlap | 0.50 | 221.00 | 0.72 | 5.76 | 2.15 |
| pool_overlap | 1.00 | 221.00 | 0.85 | 6.72 | 6.32 |
| pool_overlap@count:0 | 0.25 | 221.00 | 0.88 | 5.83 | 1.17 |
| pool_overlap@count:0 | 0.50 | 221.00 | 0.89 | 6.21 | 3.83 |
| pool_overlap@count:0 | 1.00 | 221.00 | 0.89 | 6.21 | 6.83 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  3.87       240    0.921      0.906
    GR   NaN       240    0.950      0.934

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
attention_belief        0.000
goal_recog              0.340
goal_recog_matched      0.340
insight_generic         0.900
insight_global          1.000
pool_overlap            0.326
pool_overlap@count:0    0.329

