# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=37 sessions; best trajectory attention_belief 0.36 vs best reference current 0.09 (gap +0.28, p=3.95e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.05 |
| goal_recog | 0.22 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.24 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.03 |
| goal_recog | 0.18 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.16 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.39 |
| goal_recog | 0.43 |
| insight_generic | 0.28 |
| insight_global | 0.29 |
| predicate_relax | 0.44 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.58 | 0.37 | 0.29 | 0.24 | 0.37 |
| ('GP', 'current') | 0.13 | 0.10 | 0.05 | 0.00 | 0.03 |
| ('GP', 'goal_recog') | 0.45 | 0.32 | 0.24 | 0.16 | 0.18 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.26 | 0.21 | 0.10 | 0.13 | 0.16 |
| ('GP', 'random') | 0.03 | 0.00 | 0.00 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 204.00 | 0.54 | 0.63 | 0.23 | 0.40 | 0.47 | 0.31 | 1.00 |
| current | 209.00 | 0.94 | 0.04 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| goal_recog | 255.00 | 0.90 | 0.08 | 0.31 | 0.12 | 0.68 | 0.20 | 1.00 |
| insight_generic | 255.00 | 0.92 | 0.17 | 0.17 | 0.09 | 0.30 | 0.04 | 1.00 |
| insight_global | 255.00 | 0.92 | 0.17 | 0.17 | 0.09 | 0.30 | 0.06 | 1.00 |
| predicate_relax | 209.00 | 0.62 | 0.46 | 0.18 | 0.30 | 0.51 | 0.18 | 1.00 |
| random | 255.00 | 0.99 | 0.02 | 0.79 | 0.01 | 0.79 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.41 | 0.45 |
| current | 0.06 | 0.01 | 0.93 |
| goal_recog | 0.11 | 0.40 | 0.50 |
| insight_generic | 0.01 | 0.53 | 0.46 |
| insight_global | 0.01 | 0.74 | 0.25 |
| predicate_relax | 0.14 | 0.10 | 0.76 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       161    0.335      0.279

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

