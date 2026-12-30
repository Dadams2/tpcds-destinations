# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory attention_belief 0.99 vs best reference current 0.18 (gap +0.81, p=0.000377); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.88 |
| current | 0.18 |
| goal_recog | 0.47 |
| insight_generic | 0.12 |
| insight_global | 0.18 |
| predicate_relax | 0.06 |
| random | 0.06 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.16 |
| goal_recog | 0.53 |
| insight_generic | 0.11 |
| insight_global | 0.16 |
| predicate_relax | 0.05 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.79 |
| current | 0.59 |
| goal_recog | 0.56 |
| insight_generic | 0.32 |
| insight_global | 0.38 |
| predicate_relax | 0.59 |
| random | 0.44 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 |
| ('GP', 'goal_recog') | 0.42 | 0.47 | 0.58 | 0.58 | 0.53 |
| ('GP', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'insight_global') | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.05 | 0.05 | 0.05 |
| ('GP', 'random') | 0.00 | 0.00 | 0.05 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 58.00 | 0.05 | 0.93 | 0.21 | 0.93 | 0.47 | 0.97 | 0.95 |
| current | 58.00 | 0.93 | 0.14 | 1.00 | 0.07 | 1.00 | 0.07 | 1.00 |
| goal_recog | 58.00 | 0.38 | 0.57 | 0.24 | 0.52 | 0.70 | 0.50 | 0.93 |
| insight_generic | 58.00 | 0.82 | 0.14 | 0.10 | 0.24 | 0.28 | 0.15 | 1.00 |
| insight_global | 58.00 | 0.81 | 0.14 | 0.10 | 0.24 | 0.28 | 0.22 | 1.00 |
| predicate_relax | 58.00 | 0.93 | 0.14 | 0.18 | 0.07 | 0.32 | 0.03 | 1.00 |
| random | 58.00 | 0.95 | 0.07 | 0.80 | 0.03 | 0.80 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.49 | 0.18 | 0.33 |
| current | 0.07 | 0.00 | 0.93 |
| goal_recog | 0.13 | 0.32 | 0.55 |
| insight_generic | 0.03 | 0.50 | 0.47 |
| insight_global | 0.07 | 0.74 | 0.19 |
| predicate_relax | 0.01 | 0.00 | 0.99 |
| random | 0.01 | 0.04 | 0.95 |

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
    GP   NaN       161    0.211      0.526

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

