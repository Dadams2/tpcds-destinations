# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=8 sessions; best trajectory attention_belief 0.60 vs best reference insight_generic 0.12 (gap +0.47, p=0.0781); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.00 |
| goal_recog | 0.62 |
| insight_generic | 0.12 |
| insight_global | 0.12 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.88 |
| current | 0.00 |
| goal_recog | 0.62 |
| insight_generic | 0.12 |
| insight_global | 0.12 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.54 |
| goal_recog | 0.57 |
| insight_generic | 0.31 |
| insight_global | 0.31 |
| predicate_relax | 0.57 |
| random | 0.41 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.62 | 0.62 | 0.75 | 0.50 | 0.88 |
| ('GP', 'current') | 0.12 | 0.12 | 0.12 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.62 | 0.62 | 0.50 | 0.50 | 0.62 |
| ('GP', 'insight_generic') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.12 | 0.12 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 91.00 | 0.55 | 0.30 | 0.20 | 0.43 | 0.24 | 0.40 | 0.92 |
| current | 91.00 | 0.98 | 0.00 | 1.00 | 0.00 | 1.00 | 0.08 | 1.00 |
| goal_recog | 100.00 | 0.92 | 0.00 | 0.22 | 0.02 | 0.37 | 0.27 | 0.97 |
| insight_generic | 100.00 | 0.57 | 0.28 | 0.46 | 0.64 | 0.46 | 0.43 | 1.00 |
| insight_global | 100.00 | 0.57 | 0.28 | 0.46 | 0.64 | 0.46 | 0.43 | 1.00 |
| predicate_relax | 91.00 | 0.82 | 0.22 | 0.43 | 0.11 | 0.43 | 0.15 | 1.00 |
| random | 100.00 | 0.99 | 0.00 | 0.81 | 0.02 | 0.81 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.36 | 0.51 |
| current | 0.08 | 0.00 | 0.92 |
| goal_recog | 0.09 | 0.34 | 0.57 |
| insight_generic | 0.09 | 0.17 | 0.74 |
| insight_global | 0.09 | 0.67 | 0.24 |
| predicate_relax | 0.06 | 0.00 | 0.94 |
| random | 0.00 | 0.02 | 0.97 |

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
    GP   NaN       161    0.112      0.493

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

