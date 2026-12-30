# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=52 sessions; best trajectory goal_recog 0.81 vs best reference current 0.24 (gap +0.57, p=5.48e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.73 |
| current | 0.21 |
| goal_recog | 0.77 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.31 |
| random | 0.06 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.15 |
| goal_recog | 0.83 |
| insight_generic | 0.03 |
| insight_global | 0.10 |
| predicate_relax | 0.26 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.51 |
| goal_recog | 0.62 |
| insight_generic | 0.23 |
| insight_global | 0.27 |
| predicate_relax | 0.58 |
| random | 0.41 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.89 | 0.85 | 0.81 | 0.82 | 0.81 |
| ('GP', 'current') | 0.18 | 0.18 | 0.15 | 0.17 | 0.15 |
| ('GP', 'goal_recog') | 0.89 | 0.88 | 0.85 | 0.83 | 0.83 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.24 | 0.25 | 0.25 | 0.26 | 0.28 |
| ('GP', 'random') | 0.01 | 0.04 | 0.04 | 0.08 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 160.00 | 0.31 | 0.75 | 0.31 | 0.70 | 0.50 | 0.51 | 1.00 |
| current | 196.00 | 0.73 | 0.39 | 1.00 | 0.26 | 1.00 | 0.17 | 1.00 |
| goal_recog | 201.00 | 0.33 | 0.76 | 0.16 | 0.57 | 0.41 | 0.63 | 1.00 |
| insight_generic | 201.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.39 | 0.00 | 0.92 |
| insight_global | 201.00 | 0.99 | 0.00 | 0.30 | 0.01 | 0.39 | 0.02 | 0.92 |
| predicate_relax | 196.00 | 0.64 | 0.35 | 0.88 | 0.41 | 0.88 | 0.40 | 1.00 |
| random | 201.00 | 0.94 | 0.10 | 0.71 | 0.06 | 0.71 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.58 | 0.14 |
| current | 0.17 | 0.40 | 0.42 |
| goal_recog | 0.27 | 0.59 | 0.14 |
| insight_generic | 0.00 | 0.44 | 0.56 |
| insight_global | 0.01 | 0.79 | 0.20 |
| predicate_relax | 0.15 | 0.35 | 0.51 |
| random | 0.01 | 0.34 | 0.65 |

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
    GP   NaN       161    0.665        0.6

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

