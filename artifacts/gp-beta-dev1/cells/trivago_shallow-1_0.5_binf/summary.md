# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory attention_belief 0.89 vs best reference current 0.29 (gap +0.60, p=0.0625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| current | 0.29 |
| goal_recog | 0.86 |
| insight_generic | 0.14 |
| insight_global | 0.14 |
| predicate_relax | 0.43 |
| random | 0.14 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.30 |
| goal_recog | 0.80 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.40 |
| random | 0.20 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.49 |
| goal_recog | 0.53 |
| insight_generic | 0.33 |
| insight_global | 0.29 |
| predicate_relax | 0.54 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 0.90 | 0.90 | 0.90 | 1.00 |
| ('GP', 'current') | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 |
| ('GP', 'goal_recog') | 0.90 | 0.80 | 0.80 | 0.80 | 0.80 |
| ('GP', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.30 | 0.30 | 0.30 | 0.40 | 0.40 |
| ('GP', 'random') | 0.10 | 0.10 | 0.20 | 0.20 | 0.20 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 22.00 | 0.22 | 1.00 | 0.10 | 0.64 | 0.21 | 0.68 | 0.77 |
| current | 22.00 | 0.65 | 0.33 | 1.00 | 0.18 | 1.00 | 0.18 | 1.00 |
| goal_recog | 22.00 | 0.66 | 0.00 | 0.90 | 0.36 | 0.92 | 0.68 | 1.00 |
| insight_generic | 22.00 | 0.83 | 0.17 | 0.21 | 0.09 | 0.65 | 0.04 | 0.93 |
| insight_global | 22.00 | 0.83 | 0.17 | 0.21 | 0.09 | 0.65 | 0.04 | 0.93 |
| predicate_relax | 22.00 | 0.69 | 0.17 | 0.88 | 0.27 | 1.00 | 0.23 | 1.00 |
| random | 22.00 | 0.97 | 0.00 | 0.60 | 0.00 | 0.60 | 0.04 | 0.89 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.49 | 0.22 | 0.29 |
| current | 0.18 | 0.00 | 0.82 |
| goal_recog | 0.49 | 0.24 | 0.27 |
| insight_generic | 0.01 | 0.47 | 0.52 |
| insight_global | 0.01 | 0.74 | 0.24 |
| predicate_relax | 0.21 | 0.00 | 0.79 |
| random | 0.01 | 0.03 | 0.96 |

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
    GP   NaN       161    0.124      0.221

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

