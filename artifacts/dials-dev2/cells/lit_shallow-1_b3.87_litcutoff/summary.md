# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=128 sessions; best trajectory attention_belief 0.35 vs best reference insight_global 0.09 (gap +0.27, p=3.03e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.09 |
| goal_recog | 0.18 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.15 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.10 |
| goal_recog | 0.28 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.20 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.32 |
| goal_recog | 0.39 |
| insight_generic | 0.27 |
| insight_global | 0.29 |
| predicate_relax | 0.39 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.41 | 0.46 | 0.42 | 0.44 | 0.51 |
| ('GP', 'current') | 0.07 | 0.09 | 0.08 | 0.08 | 0.09 |
| ('GP', 'goal_recog') | 0.25 | 0.30 | 0.25 | 0.21 | 0.26 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.09 | 0.12 | 0.19 | 0.20 | 0.18 |
| ('GP', 'random') | 0.01 | 0.01 | 0.02 | 0.04 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1387.00 | 0.45 | 0.62 | 0.17 | 0.50 | 0.38 | 0.43 | 1.00 |
| current | 1476.00 | 0.89 | 0.16 | 1.00 | 0.11 | 1.00 | 0.11 | 1.00 |
| goal_recog | 1757.00 | 0.76 | 0.27 | 0.48 | 0.19 | 0.77 | 0.20 | 1.00 |
| insight_generic | 1757.00 | 0.98 | 0.01 | 0.29 | 0.03 | 0.57 | 0.03 | 1.00 |
| insight_global | 1757.00 | 0.95 | 0.02 | 0.29 | 0.08 | 0.57 | 0.08 | 1.00 |
| predicate_relax | 1476.00 | 0.79 | 0.17 | 0.21 | 0.20 | 0.46 | 0.18 | 1.00 |
| random | 1757.00 | 0.97 | 0.03 | 0.74 | 0.02 | 0.74 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.39 | 0.43 |
| current | 0.11 | 0.06 | 0.83 |
| goal_recog | 0.08 | 0.48 | 0.44 |
| insight_generic | 0.01 | 0.44 | 0.56 |
| insight_global | 0.02 | 0.81 | 0.16 |
| predicate_relax | 0.07 | 0.10 | 0.82 |
| random | 0.01 | 0.06 | 0.93 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| attention_belief | 0.25 | 0.00 |  |  |  |
| attention_belief | 0.50 | 0.00 |  |  |  |
| attention_belief | 1.00 | 0.00 |  |  |  |
| current | 0.25 | 0.00 |  |  |  |
| current | 0.50 | 0.00 |  |  |  |
| current | 1.00 | 0.00 |  |  |  |
| goal_recog | 0.25 | 0.00 |  |  |  |
| goal_recog | 0.50 | 0.00 |  |  |  |
| goal_recog | 1.00 | 0.00 |  |  |  |
| insight_generic | 0.25 | 0.00 |  |  |  |
| insight_generic | 0.50 | 0.00 |  |  |  |
| insight_generic | 1.00 | 0.00 |  |  |  |
| insight_global | 0.25 | 0.00 |  |  |  |
| insight_global | 0.50 | 0.00 |  |  |  |
| insight_global | 1.00 | 0.00 |  |  |  |
| predicate_relax | 0.25 | 0.00 |  |  |  |
| predicate_relax | 0.50 | 0.00 |  |  |  |
| predicate_relax | 1.00 | 0.00 |  |  |  |
| random | 0.25 | 0.00 |  |  |  |
| random | 0.50 | 0.00 |  |  |  |
| random | 1.00 | 0.00 |  |  |  |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    GP   NaN       161    0.969      0.606

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

