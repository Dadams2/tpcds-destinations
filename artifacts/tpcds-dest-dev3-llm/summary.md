# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):


hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 |
|---|---|
| llm_goal | 0.81 |
| llm_log | 0.15 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=3.87 |
|---|---|
| llm_goal | 0.82 |
| llm_log | 0.27 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 |
|---|---|
| llm_goal | 0.85 |
| llm_log | 0.58 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=3.87', 'llm_goal') | 0.69 | 0.69 | 0.69 | 0.69 | 0.69 |
| ('G1 beta=3.87', 'llm_log') | 0.02 | 0.09 | 0.15 | 0.31 | 0.31 |
| ('G2', 'llm_goal') | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 |
| ('G2', 'llm_log') | 0.00 | 0.03 | 0.07 | 0.14 | 0.14 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.2, 0.4) | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|---|
| llm_goal | 1.00 | 1.00 | 1.00 | 0.65 |
| llm_log | 0.00 | 0.17 | 0.12 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| llm_goal | 732.00 | 0.04 | 1.00 |  | 1.00 |  | 0.73 |  |
| llm_log | 732.00 | 0.86 | 0.17 |  | 0.15 |  | 0.10 |  |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| llm_goal | 0.43 | 0.12 | 0.46 |
| llm_log | 0.02 | 0.10 | 0.88 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| llm_goal | 0.25 | 97.00 | 0.46 | 6.09 | 0.00 |
| llm_goal | 0.50 | 97.00 | 0.55 | 6.81 | 0.00 |
| llm_goal | 1.00 | 97.00 | 0.69 | 8.59 | 1.22 |
| llm_log | 0.25 | 97.00 | 0.20 | 1.93 | 0.88 |
| llm_log | 0.50 | 97.00 | 0.27 | 2.58 | 1.68 |
| llm_log | 1.00 | 97.00 | 0.34 | 2.99 | 3.19 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  3.87       100     0.97      0.912
    G2   NaN       100     0.93      0.641

