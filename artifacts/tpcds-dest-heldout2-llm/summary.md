# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):


hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| llm_goal | 0.83 | 1.00 |
| llm_log | 0.14 | 0.17 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| llm_goal | 0.79 | 1.00 |
| llm_log | 0.29 | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| llm_goal | 0.89 | 1.00 |
| llm_log | 0.69 | 0.43 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=3.87', 'llm_goal') | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 |
| ('G1 beta=3.87', 'llm_log') | 0.01 | 0.06 | 0.12 | 0.26 | 0.26 |
| ('G2', 'llm_goal') | 0.79 | 0.79 | 0.79 | 0.79 | 0.79 |
| ('G2', 'llm_log') | 0.01 | 0.02 | 0.03 | 0.10 | 0.10 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|
| llm_goal | 1.00 | 0.85 | 0.71 |
| llm_log | 0.12 | 0.08 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| llm_goal | 728.00 | 0.03 | 1.00 |  | 1.00 |  | 0.76 |  |
| llm_log | 728.00 | 0.88 | 0.15 |  | 0.12 |  | 0.07 |  |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| llm_goal | 0.48 | 0.13 | 0.39 |
| llm_log | 0.02 | 0.09 | 0.89 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| llm_goal | 0.25 | 96.00 | 0.30 | 3.59 | 0.00 |
| llm_goal | 0.50 | 96.00 | 0.54 | 5.90 | 0.00 |
| llm_goal | 1.00 | 96.00 | 0.74 | 7.82 | 1.01 |
| llm_log | 0.25 | 96.00 | 0.21 | 1.35 | 0.86 |
| llm_log | 0.50 | 96.00 | 0.28 | 1.96 | 1.89 |
| llm_log | 1.00 | 96.00 | 0.31 | 2.04 | 3.27 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  3.87       100     0.96      0.933
    G2   NaN       100     0.95      0.679

