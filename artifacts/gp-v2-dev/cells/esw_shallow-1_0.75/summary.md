# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=29 sessions; best trajectory goal_recog 0.36 vs best reference current 0.09 (gap +0.26, p=0.000252); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.07 |
| goal_recog | 0.31 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.14 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.84 |
| current | 0.19 |
| goal_recog | 0.45 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.23 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.36 |
| goal_recog | 0.44 |
| insight_generic | 0.19 |
| insight_global | 0.27 |
| predicate_relax | 0.35 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.58 | 0.26 | 0.29 | 0.32 | 0.55 |
| ('GP', 'current') | 0.16 | 0.10 | 0.10 | 0.13 | 0.19 |
| ('GP', 'goal_recog') | 0.52 | 0.32 | 0.35 | 0.39 | 0.35 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.16 | 0.10 | 0.13 | 0.16 | 0.23 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 227.00 | 0.50 | 0.46 | 0.22 | 0.55 | 0.46 | 0.34 | 0.99 |
| current | 239.00 | 0.91 | 0.10 | 1.00 | 0.09 | 1.00 | 0.08 | 1.00 |
| goal_recog | 395.00 | 0.82 | 0.12 | 0.36 | 0.17 | 0.72 | 0.22 | 1.00 |
| insight_generic | 395.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.52 | 0.00 | 1.00 |
| insight_global | 395.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.52 | 0.00 | 1.00 |
| predicate_relax | 239.00 | 0.90 | 0.10 | 0.24 | 0.09 | 0.49 | 0.10 | 1.00 |
| random | 395.00 | 0.99 | 0.02 | 0.88 | 0.01 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.40 | 0.46 |
| current | 0.08 | 0.00 | 0.91 |
| goal_recog | 0.08 | 0.27 | 0.66 |
| insight_generic | 0.00 | 0.39 | 0.61 |
| insight_global | 0.00 | 0.74 | 0.26 |
| predicate_relax | 0.03 | 0.08 | 0.89 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       229    0.148      0.306

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

