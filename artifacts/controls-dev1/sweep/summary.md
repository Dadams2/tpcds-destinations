# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- G1 beta=3.87: n=231 sessions; best trajectory goal_recog 0.40 vs best reference insight_generic 0.13 (gap +0.27, p=5.61e-15); signal PASS
- GR: n=222 sessions; best trajectory goal_recog 0.33 vs best reference insight_generic 0.14 (gap +0.19, p=2.63e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | GR |
|---|---|---|
| attention_belief | 0.26 | 0.27 |
| goal_recog | 0.64 | 0.54 |
| goal_recog_matched | 0.64 | 0.46 |
| insight_generic | 0.13 | 0.14 |
| insight_global | 0.13 | 0.14 |
| pool_overlap | 0.55 | 0.49 |
| pool_overlap@count:0 | 0.28 | 0.27 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=3.87 | GR |
|---|---|---|
| attention_belief | 0.85 | 0.98 |
| goal_recog | 0.86 | 0.97 |
| goal_recog_matched | 0.86 | 0.83 |
| insight_generic | 0.13 | 0.13 |
| insight_global | 0.13 | 0.13 |
| pool_overlap | 0.78 | 0.96 |
| pool_overlap@count:0 | 0.85 | 0.99 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | GR |
|---|---|---|
| attention_belief | 0.69 | 0.73 |
| goal_recog | 0.85 | 0.82 |
| goal_recog_matched | 0.85 | 0.77 |
| insight_generic | 0.28 | 0.31 |
| insight_global | 0.30 | 0.31 |
| pool_overlap | 0.78 | 0.79 |
| pool_overlap@count:0 | 0.69 | 0.74 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=3.87', 'attention_belief') | 0.03 | 0.09 | 0.19 | 0.25 | 0.60 |
| ('G1 beta=3.87', 'goal_recog') | 0.08 | 0.27 | 0.50 | 0.65 | 0.80 |
| ('G1 beta=3.87', 'goal_recog_matched') | 0.08 | 0.27 | 0.50 | 0.65 | 0.80 |
| ('G1 beta=3.87', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'pool_overlap') | 0.05 | 0.23 | 0.44 | 0.60 | 0.73 |
| ('G1 beta=3.87', 'pool_overlap@count:0') | 0.05 | 0.10 | 0.23 | 0.27 | 0.62 |
| ('GR', 'attention_belief') | 0.12 | 0.13 | 0.37 | 0.47 | 0.91 |
| ('GR', 'goal_recog') | 0.11 | 0.22 | 0.50 | 0.67 | 0.95 |
| ('GR', 'goal_recog_matched') | 0.12 | 0.19 | 0.42 | 0.56 | 0.82 |
| ('GR', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('GR', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('GR', 'pool_overlap') | 0.12 | 0.22 | 0.50 | 0.68 | 0.93 |
| ('GR', 'pool_overlap@count:0') | 0.12 | 0.17 | 0.42 | 0.50 | 0.91 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.2, 0.4) | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|---|
| attention_belief | 0.01 | 0.14 | 0.14 | 0.15 |
| goal_recog | 0.72 | 0.46 | 0.51 | 0.39 |
| goal_recog_matched | 0.72 | 0.46 | 0.51 | 0.39 |
| insight_generic | 0.00 | 0.33 | 0.17 | 0.12 |
| insight_global | 0.00 | 0.33 | 0.17 | 0.12 |
| pool_overlap | 0.04 | 0.17 | 0.32 | 0.36 |
| pool_overlap@count:0 | 0.01 | 0.14 | 0.22 | 0.16 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2740.00 | 0.64 | 0.40 | 0.42 | 0.38 | 0.64 | 0.24 | 1.00 |
| goal_recog | 4245.00 | 0.26 | 0.88 | 0.24 | 0.76 | 0.60 | 0.46 | 1.00 |
| goal_recog_matched | 4243.00 | 0.28 | 0.87 | 0.15 | 0.72 | 0.75 | 0.44 | 1.00 |
| insight_generic | 4245.00 | 0.91 | 0.10 | 0.30 | 0.11 | 0.50 | 0.12 | 1.00 |
| insight_global | 4245.00 | 0.91 | 0.10 | 0.30 | 0.11 | 0.50 | 0.12 | 1.00 |
| pool_overlap | 4245.00 | 0.46 | 0.59 | 0.70 | 0.62 | 0.85 | 0.41 | 1.00 |
| pool_overlap@count:0 | 4245.00 | 0.71 | 0.46 | 0.55 | 0.28 | 0.89 | 0.19 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.37 | 0.56 |
| goal_recog | 0.15 | 0.43 | 0.42 |
| goal_recog_matched | 0.17 | 0.39 | 0.44 |
| insight_generic | 0.03 | 0.87 | 0.10 |
| insight_global | 0.03 | 0.93 | 0.04 |
| pool_overlap | 0.13 | 0.47 | 0.39 |
| pool_overlap@count:0 | 0.06 | 0.43 | 0.51 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| attention_belief | 0.25 | 233.00 | 0.49 | 2.94 | 0.66 |
| attention_belief | 0.50 | 233.00 | 0.83 | 5.72 | 1.14 |
| attention_belief | 1.00 | 233.00 | 0.92 | 6.57 | 3.66 |
| goal_recog | 0.25 | 233.00 | 0.65 | 4.73 | 0.33 |
| goal_recog | 0.50 | 233.00 | 0.83 | 6.75 | 1.17 |
| goal_recog | 1.00 | 233.00 | 0.91 | 7.63 | 5.67 |
| goal_recog_matched | 0.25 | 233.00 | 0.62 | 4.53 | 0.29 |
| goal_recog_matched | 0.50 | 233.00 | 0.77 | 6.34 | 0.76 |
| goal_recog_matched | 1.00 | 233.00 | 0.91 | 7.63 | 5.67 |
| insight_generic | 0.25 | 233.00 | 0.03 | 0.39 | 3.45 |
| insight_generic | 0.50 | 233.00 | 0.06 | 0.76 | 5.79 |
| insight_generic | 1.00 | 233.00 | 0.13 | 1.70 | 11.60 |
| insight_global | 0.25 | 233.00 | 0.03 | 0.39 | 3.45 |
| insight_global | 0.50 | 233.00 | 0.06 | 0.76 | 5.79 |
| insight_global | 1.00 | 233.00 | 0.13 | 1.70 | 11.60 |
| pool_overlap | 0.25 | 233.00 | 0.45 | 3.00 | 1.06 |
| pool_overlap | 0.50 | 233.00 | 0.80 | 6.12 | 1.93 |
| pool_overlap | 1.00 | 233.00 | 0.88 | 7.07 | 6.23 |
| pool_overlap@count:0 | 0.25 | 233.00 | 0.90 | 6.22 | 1.08 |
| pool_overlap@count:0 | 0.50 | 233.00 | 0.91 | 6.63 | 3.75 |
| pool_overlap@count:0 | 1.00 | 233.00 | 0.91 | 6.63 | 6.67 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  3.87       240    0.971      0.924
    GR   NaN       240    0.933      0.924

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
attention_belief        0.000
goal_recog              0.309
goal_recog_matched      0.309
insight_generic         1.000
insight_global          1.000
pool_overlap            0.273
pool_overlap@count:0    0.277

