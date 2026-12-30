# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=54 sessions; best trajectory attention_belief 0.27 vs best reference current 0.08 (gap +0.20, p=5.46e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.06 |
| goal_recog | 0.19 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.11 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.08 |
| goal_recog | 0.30 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.21 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.32 |
| goal_recog | 0.33 |
| insight_generic | 0.25 |
| insight_global | 0.25 |
| predicate_relax | 0.36 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.43 | 0.44 | 0.44 | 0.36 | 0.44 |
| ('GP', 'current') | 0.14 | 0.11 | 0.11 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.38 | 0.33 | 0.35 | 0.29 | 0.30 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.17 | 0.17 | 0.11 | 0.14 | 0.19 |
| ('GP', 'random') | 0.02 | 0.06 | 0.02 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 317.00 | 0.57 | 0.49 | 0.23 | 0.34 | 0.45 | 0.24 | 1.00 |
| current | 328.00 | 0.94 | 0.10 | 1.00 | 0.07 | 1.00 | 0.07 | 1.00 |
| goal_recog | 419.00 | 0.93 | 0.06 | 0.40 | 0.08 | 0.74 | 0.14 | 1.00 |
| insight_generic | 419.00 | 0.99 | 0.00 | 0.17 | 0.00 | 0.30 | 0.01 | 1.00 |
| insight_global | 419.00 | 0.99 | 0.00 | 0.17 | 0.01 | 0.30 | 0.03 | 1.00 |
| predicate_relax | 328.00 | 0.81 | 0.21 | 0.17 | 0.17 | 0.50 | 0.12 | 1.00 |
| random | 419.00 | 0.98 | 0.04 | 0.79 | 0.02 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.51 | 0.38 |
| current | 0.07 | 0.05 | 0.88 |
| goal_recog | 0.07 | 0.48 | 0.45 |
| insight_generic | 0.00 | 0.54 | 0.46 |
| insight_global | 0.01 | 0.76 | 0.23 |
| predicate_relax | 0.06 | 0.24 | 0.70 |
| random | 0.00 | 0.06 | 0.94 |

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
    GP   NaN       161    0.491       0.37

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

