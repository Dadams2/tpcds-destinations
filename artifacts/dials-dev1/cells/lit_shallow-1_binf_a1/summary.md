# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=52 sessions; best trajectory goal_recog 0.79 vs best reference current 0.25 (gap +0.54, p=9e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.73 |
| current | 0.23 |
| goal_recog | 0.77 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.31 |
| random | 0.06 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.18 |
| goal_recog | 0.83 |
| insight_generic | 0.03 |
| insight_global | 0.10 |
| predicate_relax | 0.25 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.53 |
| goal_recog | 0.62 |
| insight_generic | 0.21 |
| insight_global | 0.28 |
| predicate_relax | 0.58 |
| random | 0.41 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.90 | 0.85 | 0.83 | 0.81 | 0.82 |
| ('GP', 'current') | 0.21 | 0.18 | 0.19 | 0.17 | 0.18 |
| ('GP', 'goal_recog') | 0.90 | 0.86 | 0.81 | 0.83 | 0.83 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.22 | 0.25 | 0.26 | 0.26 | 0.24 |
| ('GP', 'random') | 0.01 | 0.03 | 0.04 | 0.07 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 166.00 | 0.31 | 0.79 | 0.37 | 0.70 | 0.51 | 0.52 | 1.00 |
| current | 180.00 | 0.76 | 0.36 | 1.00 | 0.26 | 1.00 | 0.21 | 1.00 |
| goal_recog | 180.00 | 0.71 | 0.13 | 0.24 | 0.29 | 0.49 | 0.51 | 1.00 |
| insight_generic | 180.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.73 | 0.00 | 1.00 |
| insight_global | 180.00 | 0.98 | 0.00 | 0.30 | 0.02 | 0.73 | 0.02 | 1.00 |
| predicate_relax | 180.00 | 0.61 | 0.38 | 0.87 | 0.47 | 0.87 | 0.43 | 1.00 |
| random | 180.00 | 0.94 | 0.09 | 0.74 | 0.07 | 0.74 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.55 | 0.17 |
| current | 0.21 | 0.43 | 0.36 |
| goal_recog | 0.26 | 0.57 | 0.17 |
| insight_generic | 0.00 | 0.38 | 0.62 |
| insight_global | 0.01 | 0.83 | 0.16 |
| predicate_relax | 0.18 | 0.38 | 0.43 |
| random | 0.01 | 0.38 | 0.61 |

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
    GP   NaN       161    0.665      0.609

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

