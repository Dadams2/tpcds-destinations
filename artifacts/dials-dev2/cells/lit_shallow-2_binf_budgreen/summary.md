# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=97 sessions; best trajectory goal_recog 0.37 vs best reference insight_global 0.06 (gap +0.31, p=6.41e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.03 |
| goal_recog | 0.48 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.07 |
| goal_recog | 0.62 |
| insight_generic | 0.04 |
| insight_global | 0.05 |
| predicate_relax | 0.29 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.40 |
| goal_recog | 0.64 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.43 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.23 | 0.26 | 0.30 | 0.42 | 0.56 |
| ('GP', 'current') | 0.03 | 0.03 | 0.04 | 0.06 | 0.07 |
| ('GP', 'goal_recog') | 0.24 | 0.29 | 0.46 | 0.55 | 0.62 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.03 | 0.08 | 0.11 | 0.23 | 0.28 |
| ('GP', 'random') | 0.01 | 0.01 | 0.02 | 0.04 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 355.00 | 0.23 | 0.84 | 0.06 | 0.79 | 0.35 | 0.56 | 1.00 |
| current | 359.00 | 0.93 | 0.09 | 1.00 | 0.07 | 1.00 | 0.08 | 1.00 |
| goal_recog | 671.00 | 0.37 | 0.72 | 0.34 | 0.59 | 0.69 | 0.43 | 1.00 |
| insight_generic | 671.00 | 0.95 | 0.06 | 0.18 | 0.06 | 0.36 | 0.06 | 1.00 |
| insight_global | 671.00 | 0.94 | 0.06 | 0.18 | 0.06 | 0.36 | 0.07 | 1.00 |
| predicate_relax | 359.00 | 0.52 | 0.52 | 0.29 | 0.49 | 0.88 | 0.28 | 1.00 |
| random | 671.00 | 0.97 | 0.03 | 0.84 | 0.02 | 0.84 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.34 | 0.44 |
| current | 0.08 | 0.01 | 0.91 |
| goal_recog | 0.21 | 0.43 | 0.36 |
| insight_generic | 0.01 | 0.49 | 0.50 |
| insight_global | 0.01 | 0.88 | 0.11 |
| predicate_relax | 0.20 | 0.07 | 0.73 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       161    0.696      0.721

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

