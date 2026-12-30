# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=71 sessions; best trajectory attention_belief 0.43 vs best reference insight_global 0.10 (gap +0.33, p=7.14e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.10 |
| goal_recog | 0.30 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.30 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.87 |
| current | 0.18 |
| goal_recog | 0.54 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.45 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.41 |
| goal_recog | 0.47 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.48 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.52 | 0.56 | 0.61 | 0.60 | 0.85 |
| ('GP', 'current') | 0.15 | 0.12 | 0.15 | 0.11 | 0.18 |
| ('GP', 'goal_recog') | 0.50 | 0.44 | 0.54 | 0.46 | 0.52 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.27 | 0.30 | 0.23 | 0.29 | 0.45 |
| ('GP', 'random') | 0.01 | 0.07 | 0.04 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 360.00 | 0.26 | 0.81 | 0.12 | 0.75 | 0.29 | 0.54 | 1.00 |
| current | 361.00 | 0.91 | 0.09 | 1.00 | 0.10 | 1.00 | 0.10 | 1.00 |
| goal_recog | 442.00 | 0.52 | 0.50 | 0.57 | 0.48 | 0.78 | 0.40 | 1.00 |
| insight_generic | 442.00 | 0.94 | 0.06 | 0.30 | 0.07 | 0.52 | 0.06 | 1.00 |
| insight_global | 442.00 | 0.90 | 0.06 | 0.30 | 0.14 | 0.52 | 0.15 | 1.00 |
| predicate_relax | 361.00 | 0.49 | 0.59 | 0.14 | 0.46 | 0.44 | 0.32 | 1.00 |
| random | 442.00 | 0.97 | 0.04 | 0.79 | 0.03 | 0.79 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.31 | 0.43 |
| current | 0.10 | 0.00 | 0.90 |
| goal_recog | 0.23 | 0.28 | 0.49 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.04 | 0.74 | 0.21 |
| predicate_relax | 0.25 | 0.04 | 0.71 |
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
    GP   NaN       161    0.609      0.568

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

