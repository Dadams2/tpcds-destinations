# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=40 sessions; best trajectory attention_belief 0.24 vs best reference insight_global 0.07 (gap +0.16, p=0.000414); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.03 |
| goal_recog | 0.15 |
| insight_generic | 0.03 |
| insight_global | 0.07 |
| predicate_relax | 0.15 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.06 |
| goal_recog | 0.21 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.17 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.32 |
| goal_recog | 0.33 |
| insight_generic | 0.26 |
| insight_global | 0.28 |
| predicate_relax | 0.31 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.36 | 0.40 | 0.28 | 0.36 |
| ('GP', 'current') | 0.15 | 0.13 | 0.15 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.34 | 0.32 | 0.32 | 0.21 | 0.21 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.23 | 0.19 | 0.21 | 0.17 | 0.17 |
| ('GP', 'random') | 0.00 | 0.04 | 0.04 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 248.00 | 0.71 | 0.39 | 0.17 | 0.27 | 0.40 | 0.19 | 1.00 |
| current | 252.00 | 0.92 | 0.11 | 1.00 | 0.08 | 1.00 | 0.07 | 1.00 |
| goal_recog | 313.00 | 0.94 | 0.04 | 0.35 | 0.06 | 0.56 | 0.13 | 1.00 |
| insight_generic | 313.00 | 0.99 | 0.00 | 0.30 | 0.00 | 0.38 | 0.01 | 1.00 |
| insight_global | 313.00 | 0.99 | 0.00 | 0.30 | 0.01 | 0.38 | 0.03 | 1.00 |
| predicate_relax | 252.00 | 0.78 | 0.25 | 0.16 | 0.17 | 0.45 | 0.14 | 1.00 |
| random | 313.00 | 0.95 | 0.06 | 0.79 | 0.03 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.54 | 0.36 |
| current | 0.07 | 0.03 | 0.90 |
| goal_recog | 0.08 | 0.50 | 0.42 |
| insight_generic | 0.00 | 0.53 | 0.47 |
| insight_global | 0.01 | 0.75 | 0.25 |
| predicate_relax | 0.08 | 0.23 | 0.69 |
| random | 0.00 | 0.07 | 0.93 |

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
    GP   NaN       161    0.429      0.342

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

