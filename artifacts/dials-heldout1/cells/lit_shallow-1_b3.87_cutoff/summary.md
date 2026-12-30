# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=109 sessions; best trajectory attention_belief 0.50 vs best reference current 0.11 (gap +0.39, p=2.39e-15); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.08 |
| goal_recog | 0.28 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.19 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.70 |
| current | 0.08 |
| goal_recog | 0.36 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.19 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.41 |
| goal_recog | 0.45 |
| insight_generic | 0.23 |
| insight_global | 0.29 |
| predicate_relax | 0.48 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.76 | 0.58 | 0.47 | 0.45 | 0.64 |
| ('GP', 'current') | 0.14 | 0.10 | 0.08 | 0.08 | 0.09 |
| ('GP', 'goal_recog') | 0.41 | 0.35 | 0.29 | 0.28 | 0.33 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.18 | 0.16 | 0.16 | 0.16 | 0.17 |
| ('GP', 'random') | 0.07 | 0.03 | 0.03 | 0.04 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1138.00 | 0.45 | 0.58 | 0.24 | 0.51 | 0.51 | 0.47 | 1.00 |
| current | 1228.00 | 0.92 | 0.14 | 1.00 | 0.10 | 1.00 | 0.11 | 1.00 |
| goal_recog | 1475.00 | 0.77 | 0.22 | 0.36 | 0.19 | 0.67 | 0.19 | 1.00 |
| insight_generic | 1475.00 | 0.99 | 0.00 | 0.29 | 0.01 | 0.61 | 0.01 | 1.00 |
| insight_global | 1475.00 | 0.93 | 0.15 | 0.29 | 0.09 | 0.61 | 0.06 | 1.00 |
| predicate_relax | 1228.00 | 0.77 | 0.22 | 0.18 | 0.17 | 0.38 | 0.18 | 1.00 |
| random | 1475.00 | 0.98 | 0.02 | 0.72 | 0.02 | 0.72 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.44 | 0.35 |
| current | 0.11 | 0.10 | 0.79 |
| goal_recog | 0.08 | 0.31 | 0.61 |
| insight_generic | 0.00 | 0.34 | 0.66 |
| insight_global | 0.01 | 0.72 | 0.27 |
| predicate_relax | 0.07 | 0.13 | 0.80 |
| random | 0.01 | 0.07 | 0.92 |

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
    GP   NaN       321    0.548      0.558

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

