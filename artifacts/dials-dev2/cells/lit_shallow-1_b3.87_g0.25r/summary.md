# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=52 sessions; best trajectory attention_belief 0.37 vs best reference insight_global 0.10 (gap +0.28, p=1.91e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.10 |
| goal_recog | 0.13 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.15 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.05 |
| goal_recog | 0.24 |
| insight_generic | 0.07 |
| insight_global | 0.08 |
| predicate_relax | 0.14 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.36 |
| goal_recog | 0.35 |
| insight_generic | 0.32 |
| insight_global | 0.31 |
| predicate_relax | 0.43 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.44 | 0.53 | 0.41 | 0.41 | 0.37 |
| ('GP', 'current') | 0.05 | 0.07 | 0.07 | 0.09 | 0.07 |
| ('GP', 'goal_recog') | 0.24 | 0.29 | 0.29 | 0.24 | 0.24 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.05 | 0.09 | 0.10 | 0.15 | 0.14 |
| ('GP', 'random') | 0.00 | 0.02 | 0.03 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 312.00 | 0.47 | 0.60 | 0.18 | 0.47 | 0.43 | 0.38 | 1.00 |
| current | 329.00 | 0.87 | 0.12 | 1.00 | 0.15 | 1.00 | 0.09 | 1.00 |
| goal_recog | 401.00 | 0.73 | 0.35 | 0.40 | 0.21 | 0.68 | 0.19 | 1.00 |
| insight_generic | 401.00 | 0.94 | 0.05 | 0.17 | 0.03 | 0.38 | 0.08 | 1.00 |
| insight_global | 401.00 | 0.94 | 0.05 | 0.17 | 0.03 | 0.38 | 0.08 | 1.00 |
| predicate_relax | 329.00 | 0.82 | 0.20 | 0.23 | 0.13 | 0.47 | 0.12 | 1.00 |
| random | 401.00 | 0.97 | 0.02 | 0.79 | 0.04 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.42 | 0.42 |
| current | 0.09 | 0.00 | 0.91 |
| goal_recog | 0.08 | 0.34 | 0.58 |
| insight_generic | 0.01 | 0.51 | 0.47 |
| insight_global | 0.02 | 0.83 | 0.15 |
| predicate_relax | 0.05 | 0.08 | 0.87 |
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
    GP   NaN       161    0.478      0.358

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

