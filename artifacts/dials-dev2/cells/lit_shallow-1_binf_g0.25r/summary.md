# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=55 sessions; best trajectory attention_belief 0.25 vs best reference current 0.07 (gap +0.18, p=1.68e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.05 |
| goal_recog | 0.16 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.09 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.09 |
| goal_recog | 0.28 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.20 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.29 |
| goal_recog | 0.31 |
| insight_generic | 0.25 |
| insight_global | 0.25 |
| predicate_relax | 0.33 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.39 | 0.38 | 0.44 | 0.39 | 0.45 |
| ('GP', 'current') | 0.11 | 0.12 | 0.12 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.30 | 0.28 | 0.34 | 0.28 | 0.30 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.19 | 0.14 | 0.14 | 0.14 | 0.20 |
| ('GP', 'random') | 0.03 | 0.05 | 0.03 | 0.05 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 321.00 | 0.62 | 0.42 | 0.20 | 0.37 | 0.38 | 0.24 | 1.00 |
| current | 331.00 | 0.94 | 0.08 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| goal_recog | 417.00 | 0.91 | 0.09 | 0.42 | 0.10 | 0.72 | 0.15 | 1.00 |
| insight_generic | 417.00 | 0.99 | 0.00 | 0.30 | 0.00 | 0.38 | 0.01 | 1.00 |
| insight_global | 417.00 | 0.98 | 0.00 | 0.30 | 0.01 | 0.38 | 0.03 | 1.00 |
| predicate_relax | 331.00 | 0.83 | 0.22 | 0.20 | 0.17 | 0.54 | 0.11 | 1.00 |
| random | 417.00 | 0.97 | 0.04 | 0.79 | 0.02 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.47 | 0.43 |
| current | 0.06 | 0.05 | 0.89 |
| goal_recog | 0.07 | 0.49 | 0.44 |
| insight_generic | 0.00 | 0.48 | 0.52 |
| insight_global | 0.01 | 0.78 | 0.21 |
| predicate_relax | 0.07 | 0.20 | 0.73 |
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
    GP   NaN       161    0.534      0.398

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

