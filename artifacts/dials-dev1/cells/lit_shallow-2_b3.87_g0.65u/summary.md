# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=14 sessions; best trajectory goal_recog 0.07 vs best reference insight_global 0.14 (gap -0.07, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.07 |
| insight_generic | 0.00 |
| insight_global | 0.14 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| current | 0.00 |
| goal_recog | 0.14 |
| insight_generic | 0.00 |
| insight_global | 0.14 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.31 |
| goal_recog | 0.34 |
| insight_generic | 0.34 |
| insight_global | 0.41 |
| predicate_relax | 0.31 |
| random | 0.18 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.07 | 0.07 | 0.07 | 0.14 | 0.14 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.07 | 0.07 | 0.14 | 0.14 | 0.14 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 22.00 | 0.83 | 0.17 | 0.25 | 0.09 | 0.36 | 0.04 | 0.80 |
| current | 22.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 63.00 | 0.95 | 0.12 | 0.69 | 0.06 | 0.91 | 0.03 | 1.00 |
| insight_generic | 63.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.38 | 0.00 | 1.00 |
| insight_global | 63.00 | 0.87 | 0.00 | 0.30 | 0.16 | 0.38 | 0.19 | 1.00 |
| predicate_relax | 22.00 | 1.00 | 0.00 | 0.13 | 0.00 | 0.35 | 0.00 | 1.00 |
| random | 63.00 | 1.00 | 0.00 | 0.88 | 0.00 | 0.88 | 0.00 | 0.88 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.57 | 0.42 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.01 | 0.28 | 0.71 |
| insight_generic | 0.00 | 0.46 | 0.54 |
| insight_global | 0.04 | 0.74 | 0.22 |
| predicate_relax | 0.00 | 0.09 | 0.91 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       161    0.087      0.202

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

