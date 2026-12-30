# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=67 sessions; best trajectory attention_belief 0.36 vs best reference current 0.10 (gap +0.26, p=3.48e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.09 |
| goal_recog | 0.25 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.25 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.18 |
| goal_recog | 0.46 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.45 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.37 |
| goal_recog | 0.44 |
| insight_generic | 0.28 |
| insight_global | 0.28 |
| predicate_relax | 0.44 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.49 | 0.56 | 0.56 | 0.78 |
| ('GP', 'current') | 0.12 | 0.15 | 0.15 | 0.13 | 0.18 |
| ('GP', 'goal_recog') | 0.36 | 0.35 | 0.46 | 0.42 | 0.46 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.23 | 0.29 | 0.23 | 0.29 | 0.42 |
| ('GP', 'random') | 0.01 | 0.08 | 0.04 | 0.04 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 381.00 | 0.34 | 0.77 | 0.14 | 0.66 | 0.37 | 0.47 | 1.00 |
| current | 385.00 | 0.90 | 0.14 | 1.00 | 0.11 | 1.00 | 0.09 | 1.00 |
| goal_recog | 474.00 | 0.58 | 0.48 | 0.51 | 0.35 | 0.78 | 0.30 | 1.00 |
| insight_generic | 474.00 | 0.95 | 0.06 | 0.17 | 0.03 | 0.38 | 0.06 | 1.00 |
| insight_global | 474.00 | 0.92 | 0.06 | 0.17 | 0.09 | 0.38 | 0.10 | 1.00 |
| predicate_relax | 385.00 | 0.57 | 0.44 | 0.21 | 0.39 | 0.51 | 0.26 | 1.00 |
| random | 474.00 | 0.96 | 0.04 | 0.79 | 0.03 | 0.79 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.36 | 0.45 |
| current | 0.09 | 0.00 | 0.91 |
| goal_recog | 0.16 | 0.33 | 0.52 |
| insight_generic | 0.01 | 0.53 | 0.46 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.18 | 0.04 | 0.78 |
| random | 0.01 | 0.05 | 0.95 |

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
    GP   NaN       161    0.621      0.568

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

