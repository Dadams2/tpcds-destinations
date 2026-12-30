# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- G1 beta=3.87: n=231 sessions; best trajectory goal_recog 0.40 vs best reference insight_generic 0.13 (gap +0.27, p=5.61e-15); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 |
|---|---|
| attention_belief | 0.26 |
| goal_recog | 0.64 |
| insight_context | 0.27 |
| insight_generic | 0.13 |
| insight_global | 0.13 |
| pool_overlap@count:0 | 0.28 |
| pool_overlap@count:0.5 | 0.55 |
| pool_overlap@count:0.8 | 0.54 |
| pool_overlap@count:1 | 0.55 |
| pool_overlap@jaccard:0 | 0.28 |
| pool_overlap@jaccard:0.5 | 0.34 |
| pool_overlap@jaccard:0.8 | 0.45 |
| pool_overlap@jaccard:1 | 0.50 |
| pool_overlap@precision:0 | 0.29 |
| pool_overlap@precision:0.5 | 0.35 |
| pool_overlap@precision:0.8 | 0.40 |
| pool_overlap@precision:1 | 0.41 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=3.87 |
|---|---|
| attention_belief | 0.85 |
| goal_recog | 0.86 |
| insight_context | 0.85 |
| insight_generic | 0.13 |
| insight_global | 0.13 |
| pool_overlap@count:0 | 0.85 |
| pool_overlap@count:0.5 | 0.79 |
| pool_overlap@count:0.8 | 0.78 |
| pool_overlap@count:1 | 0.78 |
| pool_overlap@jaccard:0 | 0.85 |
| pool_overlap@jaccard:0.5 | 0.89 |
| pool_overlap@jaccard:0.8 | 0.83 |
| pool_overlap@jaccard:1 | 0.77 |
| pool_overlap@precision:0 | 0.89 |
| pool_overlap@precision:0.5 | 0.80 |
| pool_overlap@precision:0.8 | 0.66 |
| pool_overlap@precision:1 | 0.59 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 |
|---|---|
| attention_belief | 0.69 |
| goal_recog | 0.85 |
| insight_context | 0.68 |
| insight_generic | 0.28 |
| insight_global | 0.30 |
| pool_overlap@count:0 | 0.69 |
| pool_overlap@count:0.5 | 0.78 |
| pool_overlap@count:0.8 | 0.77 |
| pool_overlap@count:1 | 0.78 |
| pool_overlap@jaccard:0 | 0.69 |
| pool_overlap@jaccard:0.5 | 0.72 |
| pool_overlap@jaccard:0.8 | 0.76 |
| pool_overlap@jaccard:1 | 0.78 |
| pool_overlap@precision:0 | 0.70 |
| pool_overlap@precision:0.5 | 0.74 |
| pool_overlap@precision:0.8 | 0.75 |
| pool_overlap@precision:1 | 0.75 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=3.87', 'attention_belief') | 0.03 | 0.09 | 0.19 | 0.25 | 0.60 |
| ('G1 beta=3.87', 'goal_recog') | 0.08 | 0.27 | 0.50 | 0.65 | 0.80 |
| ('G1 beta=3.87', 'insight_context') | 0.03 | 0.09 | 0.19 | 0.25 | 0.60 |
| ('G1 beta=3.87', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'pool_overlap@count:0') | 0.05 | 0.10 | 0.23 | 0.27 | 0.62 |
| ('G1 beta=3.87', 'pool_overlap@count:0.5') | 0.05 | 0.22 | 0.42 | 0.57 | 0.73 |
| ('G1 beta=3.87', 'pool_overlap@count:0.8') | 0.05 | 0.22 | 0.44 | 0.58 | 0.71 |
| ('G1 beta=3.87', 'pool_overlap@count:1') | 0.05 | 0.23 | 0.44 | 0.60 | 0.73 |
| ('G1 beta=3.87', 'pool_overlap@jaccard:0') | 0.05 | 0.10 | 0.23 | 0.27 | 0.62 |
| ('G1 beta=3.87', 'pool_overlap@jaccard:0.5') | 0.05 | 0.12 | 0.25 | 0.32 | 0.67 |
| ('G1 beta=3.87', 'pool_overlap@jaccard:0.8') | 0.05 | 0.15 | 0.35 | 0.46 | 0.73 |
| ('G1 beta=3.87', 'pool_overlap@jaccard:1') | 0.04 | 0.14 | 0.36 | 0.48 | 0.72 |
| ('G1 beta=3.87', 'pool_overlap@precision:0') | 0.05 | 0.10 | 0.24 | 0.28 | 0.64 |
| ('G1 beta=3.87', 'pool_overlap@precision:0.5') | 0.05 | 0.11 | 0.25 | 0.30 | 0.60 |
| ('G1 beta=3.87', 'pool_overlap@precision:0.8') | 0.04 | 0.14 | 0.28 | 0.40 | 0.56 |
| ('G1 beta=3.87', 'pool_overlap@precision:1') | 0.04 | 0.13 | 0.30 | 0.40 | 0.53 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.2, 0.4) | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|---|
| attention_belief | 0.01 | 0.14 | 0.14 | 0.15 |
| goal_recog | 0.72 | 0.46 | 0.51 | 0.39 |
| insight_context | 0.01 | 0.14 | 0.15 | 0.14 |
| insight_generic | 0.00 | 0.33 | 0.17 | 0.12 |
| insight_global | 0.00 | 0.33 | 0.17 | 0.12 |
| pool_overlap@count:0 | 0.01 | 0.14 | 0.22 | 0.16 |
| pool_overlap@count:0.5 | 0.00 | 0.13 | 0.28 | 0.35 |
| pool_overlap@count:0.8 | 0.00 | 0.11 | 0.29 | 0.36 |
| pool_overlap@count:1 | 0.04 | 0.17 | 0.32 | 0.36 |
| pool_overlap@jaccard:0 | 0.01 | 0.14 | 0.25 | 0.16 |
| pool_overlap@jaccard:0.5 | 0.00 | 0.19 | 0.25 | 0.19 |
| pool_overlap@jaccard:0.8 | 0.00 | 0.27 | 0.33 | 0.26 |
| pool_overlap@jaccard:1 | 0.11 | 0.29 | 0.37 | 0.28 |
| pool_overlap@precision:0 | 0.01 | 0.20 | 0.28 | 0.16 |
| pool_overlap@precision:0.5 | 0.14 | 0.33 | 0.31 | 0.17 |
| pool_overlap@precision:0.8 | 0.15 | 0.35 | 0.36 | 0.22 |
| pool_overlap@precision:1 | 0.17 | 0.37 | 0.39 | 0.22 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1857.00 | 0.64 | 0.40 | 0.42 | 0.37 | 0.62 | 0.22 | 0.99 |
| goal_recog | 2866.00 | 0.21 | 0.92 | 0.13 | 0.83 | 0.56 | 0.49 | 1.00 |
| insight_context | 1857.00 | 0.67 | 0.39 | 0.47 | 0.36 | 0.64 | 0.21 | 0.99 |
| insight_generic | 2866.00 | 0.90 | 0.12 | 0.30 | 0.11 | 0.60 | 0.13 | 1.00 |
| insight_global | 2866.00 | 0.90 | 0.12 | 0.30 | 0.11 | 0.60 | 0.13 | 1.00 |
| pool_overlap@count:0 | 2866.00 | 0.72 | 0.44 | 0.60 | 0.28 | 0.89 | 0.16 | 1.00 |
| pool_overlap@count:0.5 | 2866.00 | 0.55 | 0.50 | 0.57 | 0.54 | 0.83 | 0.40 | 1.00 |
| pool_overlap@count:0.8 | 2866.00 | 0.50 | 0.53 | 0.68 | 0.60 | 0.84 | 0.41 | 1.00 |
| pool_overlap@count:1 | 2866.00 | 0.42 | 0.62 | 0.67 | 0.65 | 0.86 | 0.42 | 1.00 |
| pool_overlap@jaccard:0 | 2866.00 | 0.71 | 0.44 | 0.40 | 0.27 | 0.61 | 0.17 | 1.00 |
| pool_overlap@jaccard:0.5 | 2866.00 | 0.66 | 0.43 | 0.48 | 0.34 | 0.62 | 0.21 | 1.00 |
| pool_overlap@jaccard:0.8 | 2866.00 | 0.55 | 0.50 | 0.51 | 0.45 | 0.63 | 0.31 | 1.00 |
| pool_overlap@jaccard:1 | 2866.00 | 0.49 | 0.56 | 0.54 | 0.52 | 0.75 | 0.34 | 1.00 |
| pool_overlap@precision:0 | 2866.00 | 0.67 | 0.48 | 0.52 | 0.29 | 0.69 | 0.17 | 1.00 |
| pool_overlap@precision:0.5 | 2866.00 | 0.64 | 0.41 | 0.54 | 0.34 | 0.78 | 0.20 | 1.00 |
| pool_overlap@precision:0.8 | 2866.00 | 0.60 | 0.41 | 0.56 | 0.36 | 0.78 | 0.27 | 1.00 |
| pool_overlap@precision:1 | 2866.00 | 0.58 | 0.45 | 0.64 | 0.42 | 0.86 | 0.29 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.34 | 0.59 |
| goal_recog | 0.16 | 0.41 | 0.43 |
| insight_context | 0.07 | 0.35 | 0.58 |
| insight_generic | 0.03 | 0.86 | 0.10 |
| insight_global | 0.03 | 0.93 | 0.04 |
| pool_overlap@count:0 | 0.06 | 0.40 | 0.54 |
| pool_overlap@count:0.5 | 0.13 | 0.45 | 0.41 |
| pool_overlap@count:0.8 | 0.14 | 0.45 | 0.41 |
| pool_overlap@count:1 | 0.14 | 0.46 | 0.40 |
| pool_overlap@jaccard:0 | 0.06 | 0.40 | 0.54 |
| pool_overlap@jaccard:0.5 | 0.07 | 0.41 | 0.53 |
| pool_overlap@jaccard:0.8 | 0.10 | 0.41 | 0.49 |
| pool_overlap@jaccard:1 | 0.10 | 0.41 | 0.48 |
| pool_overlap@precision:0 | 0.06 | 0.40 | 0.54 |
| pool_overlap@precision:0.5 | 0.06 | 0.39 | 0.55 |
| pool_overlap@precision:0.8 | 0.08 | 0.39 | 0.54 |
| pool_overlap@precision:1 | 0.08 | 0.38 | 0.54 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| attention_belief | 0.25 | 233.00 | 0.51 | 3.15 | 0.76 |
| attention_belief | 0.50 | 233.00 | 0.86 | 5.91 | 1.33 |
| attention_belief | 1.00 | 233.00 | 0.92 | 6.57 | 3.66 |
| goal_recog | 0.25 | 233.00 | 0.52 | 3.94 | 0.18 |
| goal_recog | 0.50 | 233.00 | 0.77 | 6.22 | 0.64 |
| goal_recog | 1.00 | 233.00 | 0.91 | 7.63 | 5.67 |
| insight_context | 0.25 | 233.00 | 0.48 | 2.91 | 0.83 |
| insight_context | 0.50 | 233.00 | 0.84 | 5.63 | 1.49 |
| insight_context | 1.00 | 233.00 | 0.91 | 6.53 | 3.67 |
| insight_generic | 0.25 | 233.00 | 0.03 | 0.39 | 3.45 |
| insight_generic | 0.50 | 233.00 | 0.06 | 0.86 | 7.09 |
| insight_generic | 1.00 | 233.00 | 0.13 | 1.70 | 11.60 |
| insight_global | 0.25 | 233.00 | 0.03 | 0.39 | 3.45 |
| insight_global | 0.50 | 233.00 | 0.06 | 0.86 | 7.09 |
| insight_global | 1.00 | 233.00 | 0.13 | 1.70 | 11.60 |
| pool_overlap@count:0 | 0.25 | 233.00 | 0.90 | 6.22 | 1.08 |
| pool_overlap@count:0 | 0.50 | 233.00 | 0.91 | 6.63 | 3.75 |
| pool_overlap@count:0 | 1.00 | 233.00 | 0.91 | 6.63 | 6.67 |
| pool_overlap@count:0.5 | 0.25 | 233.00 | 0.59 | 3.26 | 1.12 |
| pool_overlap@count:0.5 | 0.50 | 233.00 | 0.90 | 6.61 | 1.79 |
| pool_overlap@count:0.5 | 1.00 | 233.00 | 0.91 | 7.15 | 6.15 |
| pool_overlap@count:0.8 | 0.25 | 233.00 | 0.46 | 2.56 | 1.14 |
| pool_overlap@count:0.8 | 0.50 | 233.00 | 0.80 | 5.84 | 1.51 |
| pool_overlap@count:0.8 | 1.00 | 233.00 | 0.89 | 7.09 | 6.21 |
| pool_overlap@count:1 | 0.25 | 233.00 | 0.41 | 2.49 | 1.12 |
| pool_overlap@count:1 | 0.50 | 233.00 | 0.75 | 5.63 | 1.59 |
| pool_overlap@count:1 | 1.00 | 233.00 | 0.88 | 7.07 | 6.23 |
| pool_overlap@jaccard:0 | 0.25 | 233.00 | 0.91 | 6.19 | 1.03 |
| pool_overlap@jaccard:0 | 0.50 | 233.00 | 0.92 | 6.66 | 3.67 |
| pool_overlap@jaccard:0 | 1.00 | 233.00 | 0.92 | 6.67 | 6.63 |
| pool_overlap@jaccard:0.5 | 0.25 | 233.00 | 0.69 | 3.64 | 0.92 |
| pool_overlap@jaccard:0.5 | 0.50 | 233.00 | 0.91 | 6.41 | 1.82 |
| pool_overlap@jaccard:0.5 | 1.00 | 233.00 | 0.91 | 6.71 | 6.59 |
| pool_overlap@jaccard:0.8 | 0.25 | 233.00 | 0.50 | 2.63 | 1.00 |
| pool_overlap@jaccard:0.8 | 0.50 | 233.00 | 0.80 | 5.21 | 2.04 |
| pool_overlap@jaccard:0.8 | 1.00 | 233.00 | 0.88 | 6.91 | 6.39 |
| pool_overlap@jaccard:1 | 0.25 | 233.00 | 0.41 | 2.28 | 1.04 |
| pool_overlap@jaccard:1 | 0.50 | 233.00 | 0.63 | 4.42 | 2.25 |
| pool_overlap@jaccard:1 | 1.00 | 233.00 | 0.81 | 6.54 | 6.76 |
| pool_overlap@precision:0 | 0.25 | 233.00 | 0.91 | 6.26 | 1.04 |
| pool_overlap@precision:0 | 0.50 | 233.00 | 0.92 | 6.67 | 3.71 |
| pool_overlap@precision:0 | 1.00 | 233.00 | 0.92 | 6.67 | 6.63 |
| pool_overlap@precision:0.5 | 0.25 | 233.00 | 0.57 | 3.04 | 1.21 |
| pool_overlap@precision:0.5 | 0.50 | 233.00 | 0.83 | 5.78 | 2.41 |
| pool_overlap@precision:0.5 | 1.00 | 233.00 | 0.83 | 6.01 | 7.29 |
| pool_overlap@precision:0.8 | 0.25 | 233.00 | 0.40 | 2.06 | 1.57 |
| pool_overlap@precision:0.8 | 0.50 | 233.00 | 0.64 | 3.94 | 3.19 |
| pool_overlap@precision:0.8 | 1.00 | 233.00 | 0.74 | 5.91 | 7.39 |
| pool_overlap@precision:1 | 0.25 | 233.00 | 0.33 | 1.90 | 1.57 |
| pool_overlap@precision:1 | 0.50 | 233.00 | 0.49 | 3.32 | 3.47 |
| pool_overlap@precision:1 | 1.00 | 233.00 | 0.68 | 5.63 | 7.67 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  3.87       240    0.971      0.924

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
attention_belief              0.000
goal_recog                    0.309
insight_context               0.000
insight_generic               1.000
insight_global                1.000
pool_overlap@count:0          0.277
pool_overlap@count:0.5        0.261
pool_overlap@count:0.8        0.261
pool_overlap@count:1          0.273
pool_overlap@jaccard:0        0.276
pool_overlap@jaccard:0.5      0.261
pool_overlap@jaccard:0.8      0.261
pool_overlap@jaccard:1        0.273
pool_overlap@precision:0      0.276
pool_overlap@precision:0.5    0.261
pool_overlap@precision:0.8    0.261
pool_overlap@precision:1      0.276

