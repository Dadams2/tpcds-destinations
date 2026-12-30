# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=25 sessions; best trajectory attention_belief 0.19 vs best reference current 0.07 (gap +0.13, p=0.00781); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.16 |
| current | 0.04 |
| goal_recog | 0.16 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.16 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.17 |
| goal_recog | 0.61 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.33 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.25 |
| goal_recog | 0.29 |
| insight_generic | 0.22 |
| insight_global | 0.22 |
| predicate_relax | 0.30 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.36 | 0.36 | 0.69 | 0.69 | 0.81 |
| ('GP', 'current') | 0.14 | 0.14 | 0.19 | 0.14 | 0.17 |
| ('GP', 'goal_recog') | 0.25 | 0.28 | 0.50 | 0.50 | 0.61 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.17 | 0.17 | 0.25 | 0.28 | 0.33 |
| ('GP', 'random') | 0.03 | 0.03 | 0.03 | 0.06 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 50.00 | 0.57 | 0.42 | 0.25 | 0.44 | 0.41 | 0.28 | 1.00 |
| current | 50.00 | 0.87 | 0.25 | 1.00 | 0.16 | 1.00 | 0.08 | 1.00 |
| goal_recog | 67.00 | 0.80 | 0.18 | 0.57 | 0.18 | 0.69 | 0.18 | 0.97 |
| insight_generic | 67.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.72 | 0.00 | 1.00 |
| insight_global | 67.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.72 | 0.00 | 1.00 |
| predicate_relax | 50.00 | 0.59 | 0.50 | 0.36 | 0.36 | 1.00 | 0.20 | 1.00 |
| random | 67.00 | 0.97 | 0.06 | 0.84 | 0.03 | 0.84 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.35 | 0.51 |
| current | 0.08 | 0.00 | 0.92 |
| goal_recog | 0.09 | 0.28 | 0.62 |
| insight_generic | 0.00 | 0.42 | 0.58 |
| insight_global | 0.00 | 0.88 | 0.12 |
| predicate_relax | 0.20 | 0.03 | 0.77 |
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
    GP   NaN       161     0.36      0.485

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

