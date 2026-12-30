# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=79 sessions; best trajectory attention_belief 0.41 vs best reference current 0.08 (gap +0.33, p=1.08e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.08 |
| goal_recog | 0.30 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.24 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.87 |
| current | 0.14 |
| goal_recog | 0.51 |
| insight_generic | 0.06 |
| insight_global | 0.07 |
| predicate_relax | 0.43 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.36 |
| goal_recog | 0.43 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.41 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.44 | 0.56 | 0.57 | 0.59 | 0.87 |
| ('GP', 'current') | 0.10 | 0.10 | 0.13 | 0.11 | 0.14 |
| ('GP', 'goal_recog') | 0.44 | 0.42 | 0.47 | 0.44 | 0.51 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.20 | 0.27 | 0.22 | 0.28 | 0.43 |
| ('GP', 'random') | 0.03 | 0.06 | 0.02 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 335.00 | 0.31 | 0.75 | 0.11 | 0.66 | 0.35 | 0.52 | 1.00 |
| current | 337.00 | 0.92 | 0.08 | 1.00 | 0.08 | 1.00 | 0.08 | 1.00 |
| goal_recog | 417.00 | 0.59 | 0.40 | 0.54 | 0.39 | 0.83 | 0.36 | 1.00 |
| insight_generic | 417.00 | 0.94 | 0.06 | 0.28 | 0.08 | 0.52 | 0.08 | 1.00 |
| insight_global | 417.00 | 0.93 | 0.06 | 0.28 | 0.08 | 0.52 | 0.10 | 1.00 |
| predicate_relax | 337.00 | 0.50 | 0.59 | 0.19 | 0.46 | 0.57 | 0.28 | 1.00 |
| random | 417.00 | 0.97 | 0.04 | 0.81 | 0.03 | 0.81 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.29 | 0.49 |
| current | 0.08 | 0.00 | 0.92 |
| goal_recog | 0.20 | 0.29 | 0.52 |
| insight_generic | 0.02 | 0.43 | 0.55 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.20 | 0.05 | 0.75 |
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
    GP   NaN       161    0.658      0.597

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

