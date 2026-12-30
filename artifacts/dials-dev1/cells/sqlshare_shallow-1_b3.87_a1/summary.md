# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=18 sessions; best trajectory attention_belief 1.00 vs best reference current 0.33 (gap +0.67, p=0.000488); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.33 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.33 |
| random | 0.06 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.21 |
| goal_recog | 1.00 |
| insight_generic | 0.03 |
| insight_global | 0.07 |
| predicate_relax | 0.21 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.63 |
| goal_recog | 0.71 |
| insight_generic | 0.20 |
| insight_global | 0.24 |
| predicate_relax | 0.58 |
| random | 0.44 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.07 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 32.00 | 0.00 | 1.00 | 0.05 | 1.00 | 0.08 | 1.00 | 0.52 |
| current | 32.00 | 0.60 | 0.50 | 1.00 | 0.50 | 1.00 | 0.34 | 1.00 |
| goal_recog | 32.00 | 0.00 | 1.00 | 0.42 | 1.00 | 0.86 | 1.00 | 1.00 |
| insight_generic | 32.00 | 1.00 | 0.00 | 0.10 | 0.00 | 0.33 | 0.00 | 0.90 |
| insight_global | 32.00 | 1.00 | 0.00 | 0.10 | 0.00 | 0.33 | 0.00 | 0.90 |
| predicate_relax | 32.00 | 0.40 | 0.75 | 0.78 | 0.56 | 1.00 | 0.34 | 1.00 |
| random | 32.00 | 0.97 | 0.00 | 0.73 | 0.06 | 0.73 | 0.03 | 0.92 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.57 | 0.21 | 0.21 |
| current | 0.34 | 0.09 | 0.56 |
| goal_recog | 0.57 | 0.22 | 0.21 |
| insight_generic | 0.00 | 0.56 | 0.44 |
| insight_global | 0.00 | 0.91 | 0.09 |
| predicate_relax | 0.35 | 0.06 | 0.60 |
| random | 0.01 | 0.30 | 0.69 |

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
    GP   NaN       161    0.354      0.591

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

