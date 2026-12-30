# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=54 sessions; best trajectory attention_belief 0.60 vs best reference current 0.16 (gap +0.44, p=1.16e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.19 |
| goal_recog | 0.57 |
| insight_generic | 0.04 |
| insight_global | 0.09 |
| predicate_relax | 0.30 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.13 |
| goal_recog | 0.69 |
| insight_generic | 0.03 |
| insight_global | 0.07 |
| predicate_relax | 0.31 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.49 |
| goal_recog | 0.57 |
| insight_generic | 0.27 |
| insight_global | 0.30 |
| predicate_relax | 0.56 |
| random | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.70 | 0.66 | 0.69 | 0.73 | 0.81 |
| ('GP', 'current') | 0.13 | 0.12 | 0.13 | 0.12 | 0.15 |
| ('GP', 'goal_recog') | 0.70 | 0.64 | 0.61 | 0.64 | 0.69 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.21 | 0.19 | 0.22 | 0.27 | 0.31 |
| ('GP', 'random') | 0.01 | 0.03 | 0.03 | 0.01 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 219.00 | 0.24 | 0.84 | 0.09 | 0.72 | 0.29 | 0.57 | 1.00 |
| current | 237.00 | 0.84 | 0.19 | 1.00 | 0.15 | 1.00 | 0.14 | 1.00 |
| goal_recog | 282.00 | 0.56 | 0.50 | 0.33 | 0.36 | 0.70 | 0.45 | 1.00 |
| insight_generic | 282.00 | 0.98 | 0.00 | 0.19 | 0.04 | 0.37 | 0.04 | 1.00 |
| insight_global | 282.00 | 0.96 | 0.00 | 0.19 | 0.06 | 0.37 | 0.06 | 1.00 |
| predicate_relax | 237.00 | 0.61 | 0.49 | 0.24 | 0.37 | 0.86 | 0.27 | 1.00 |
| random | 282.00 | 0.95 | 0.04 | 0.75 | 0.04 | 0.75 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.45 | 0.29 |
| current | 0.14 | 0.22 | 0.64 |
| goal_recog | 0.21 | 0.50 | 0.29 |
| insight_generic | 0.01 | 0.55 | 0.44 |
| insight_global | 0.01 | 0.90 | 0.09 |
| predicate_relax | 0.16 | 0.23 | 0.61 |
| random | 0.01 | 0.23 | 0.77 |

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
    GP   NaN       161    0.565      0.513

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

