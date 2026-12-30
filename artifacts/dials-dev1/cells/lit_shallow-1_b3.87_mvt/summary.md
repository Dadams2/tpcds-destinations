# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=61 sessions; best trajectory attention_belief 0.35 vs best reference insight_global 0.10 (gap +0.26, p=4.61e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.07 |
| goal_recog | 0.15 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.16 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| current | 0.13 |
| goal_recog | 0.27 |
| insight_generic | 0.04 |
| insight_global | 0.09 |
| predicate_relax | 0.30 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.31 |
| goal_recog | 0.31 |
| insight_generic | 0.28 |
| insight_global | 0.30 |
| predicate_relax | 0.38 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.46 | 0.49 | 0.49 | 0.44 | 0.73 |
| ('GP', 'current') | 0.07 | 0.09 | 0.09 | 0.09 | 0.11 |
| ('GP', 'goal_recog') | 0.26 | 0.30 | 0.31 | 0.26 | 0.27 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.07 | 0.09 | 0.14 | 0.17 | 0.29 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.03 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 313.00 | 0.52 | 0.58 | 0.21 | 0.36 | 0.38 | 0.40 | 1.00 |
| current | 322.00 | 0.91 | 0.09 | 1.00 | 0.11 | 1.00 | 0.07 | 1.00 |
| goal_recog | 382.00 | 0.75 | 0.19 | 0.46 | 0.24 | 0.79 | 0.24 | 1.00 |
| insight_generic | 382.00 | 0.94 | 0.05 | 0.36 | 0.06 | 0.70 | 0.03 | 1.00 |
| insight_global | 382.00 | 0.93 | 0.07 | 0.36 | 0.07 | 0.70 | 0.07 | 1.00 |
| predicate_relax | 322.00 | 0.82 | 0.14 | 0.24 | 0.15 | 0.58 | 0.15 | 1.00 |
| random | 382.00 | 0.98 | 0.02 | 0.81 | 0.01 | 0.81 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.44 | 0.39 |
| current | 0.07 | 0.03 | 0.89 |
| goal_recog | 0.11 | 0.39 | 0.51 |
| insight_generic | 0.01 | 0.39 | 0.60 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.06 | 0.06 | 0.88 |
| random | 0.00 | 0.05 | 0.94 |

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
    GP   NaN       161    0.516      0.528

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

