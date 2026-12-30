# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=19 sessions; best trajectory attention_belief 0.36 vs best reference current 0.14 (gap +0.22, p=0.00391); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.16 |
| goal_recog | 0.32 |
| insight_generic | 0.00 |
| insight_global | 0.11 |
| predicate_relax | 0.26 |
| random | 0.16 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| current | 0.14 |
| goal_recog | 0.62 |
| insight_generic | 0.00 |
| insight_global | 0.07 |
| predicate_relax | 0.21 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.40 |
| goal_recog | 0.40 |
| insight_generic | 0.25 |
| insight_global | 0.29 |
| predicate_relax | 0.44 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.52 | 0.52 | 0.72 | 0.76 | 0.86 |
| ('GP', 'current') | 0.10 | 0.10 | 0.14 | 0.14 | 0.14 |
| ('GP', 'goal_recog') | 0.31 | 0.31 | 0.55 | 0.52 | 0.62 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.21 | 0.21 | 0.21 |
| ('GP', 'random') | 0.00 | 0.00 | 0.07 | 0.10 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 41.00 | 0.42 | 0.60 | 0.26 | 0.45 | 0.46 | 0.41 | 1.00 |
| current | 41.00 | 0.79 | 0.20 | 1.00 | 0.20 | 1.00 | 0.12 | 1.00 |
| goal_recog | 51.00 | 0.66 | 0.46 | 0.44 | 0.35 | 0.69 | 0.28 | 1.00 |
| insight_generic | 51.00 | 1.00 | 0.00 | 0.19 | 0.00 | 0.38 | 0.00 | 1.00 |
| insight_global | 51.00 | 0.95 | 0.00 | 0.19 | 0.08 | 0.38 | 0.12 | 1.00 |
| predicate_relax | 41.00 | 0.64 | 0.50 | 0.22 | 0.35 | 0.51 | 0.24 | 1.00 |
| random | 51.00 | 0.93 | 0.08 | 0.84 | 0.04 | 0.84 | 0.06 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.32 | 0.46 |
| current | 0.12 | 0.00 | 0.88 |
| goal_recog | 0.13 | 0.29 | 0.58 |
| insight_generic | 0.00 | 0.49 | 0.51 |
| insight_global | 0.02 | 0.79 | 0.18 |
| predicate_relax | 0.12 | 0.10 | 0.78 |
| random | 0.01 | 0.02 | 0.96 |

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
    GP   NaN       161    0.292      0.458

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

