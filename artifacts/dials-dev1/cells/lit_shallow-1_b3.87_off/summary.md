# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=61 sessions; best trajectory attention_belief 0.41 vs best reference insight_global 0.11 (gap +0.30, p=7.74e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.05 |
| goal_recog | 0.13 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.10 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.11 |
| goal_recog | 0.26 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.21 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.33 |
| goal_recog | 0.31 |
| insight_generic | 0.29 |
| insight_global | 0.31 |
| predicate_relax | 0.38 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.56 | 0.51 | 0.51 | 0.69 |
| ('GP', 'current') | 0.10 | 0.11 | 0.14 | 0.13 | 0.11 |
| ('GP', 'goal_recog') | 0.23 | 0.31 | 0.33 | 0.26 | 0.26 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.09 | 0.09 | 0.17 | 0.13 | 0.20 |
| ('GP', 'random') | 0.01 | 0.00 | 0.06 | 0.03 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 426.00 | 0.42 | 0.66 | 0.17 | 0.54 | 0.29 | 0.50 | 1.00 |
| current | 433.00 | 0.89 | 0.08 | 1.00 | 0.12 | 1.00 | 0.15 | 1.00 |
| goal_recog | 511.00 | 0.68 | 0.38 | 0.44 | 0.28 | 0.73 | 0.24 | 1.00 |
| insight_generic | 511.00 | 0.95 | 0.04 | 0.30 | 0.05 | 0.52 | 0.05 | 1.00 |
| insight_global | 511.00 | 0.95 | 0.04 | 0.30 | 0.06 | 0.52 | 0.08 | 1.00 |
| predicate_relax | 433.00 | 0.80 | 0.20 | 0.19 | 0.16 | 0.40 | 0.16 | 1.00 |
| random | 511.00 | 0.97 | 0.02 | 0.79 | 0.02 | 0.79 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.38 | 0.39 |
| current | 0.15 | 0.02 | 0.84 |
| goal_recog | 0.11 | 0.35 | 0.54 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.02 | 0.74 | 0.24 |
| predicate_relax | 0.07 | 0.07 | 0.87 |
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
    GP   NaN       161    0.516      0.512

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

