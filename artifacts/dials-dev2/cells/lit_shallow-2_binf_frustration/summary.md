# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=77 sessions; best trajectory goal_recog 0.34 vs best reference insight_generic 0.05 (gap +0.29, p=6.09e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.01 |
| goal_recog | 0.47 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.07 |
| goal_recog | 0.62 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.30 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.41 |
| goal_recog | 0.63 |
| insight_generic | 0.28 |
| insight_global | 0.29 |
| predicate_relax | 0.45 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.23 | 0.23 | 0.33 | 0.40 | 0.56 |
| ('GP', 'current') | 0.02 | 0.02 | 0.04 | 0.05 | 0.07 |
| ('GP', 'goal_recog') | 0.24 | 0.26 | 0.42 | 0.52 | 0.62 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.02 | 0.07 | 0.13 | 0.25 | 0.30 |
| ('GP', 'random') | 0.00 | 0.01 | 0.02 | 0.03 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 199.00 | 0.19 | 0.94 | 0.10 | 0.84 | 0.36 | 0.56 | 1.00 |
| current | 199.00 | 0.90 | 0.14 | 1.00 | 0.10 | 1.00 | 0.07 | 1.00 |
| goal_recog | 411.00 | 0.41 | 0.69 | 0.34 | 0.52 | 0.71 | 0.39 | 1.00 |
| insight_generic | 411.00 | 0.95 | 0.10 | 0.17 | 0.05 | 0.36 | 0.06 | 1.00 |
| insight_global | 411.00 | 0.95 | 0.10 | 0.17 | 0.05 | 0.36 | 0.06 | 1.00 |
| predicate_relax | 199.00 | 0.47 | 0.62 | 0.30 | 0.57 | 0.85 | 0.32 | 1.00 |
| random | 411.00 | 0.97 | 0.03 | 0.86 | 0.02 | 0.86 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.35 | 0.41 |
| current | 0.07 | 0.01 | 0.92 |
| goal_recog | 0.21 | 0.41 | 0.39 |
| insight_generic | 0.01 | 0.49 | 0.50 |
| insight_global | 0.01 | 0.85 | 0.14 |
| predicate_relax | 0.23 | 0.08 | 0.69 |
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
    GP   NaN       161    0.571       0.72

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

