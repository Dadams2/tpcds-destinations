# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=9 sessions; best trajectory attention_belief 0.28 vs best reference insight_generic 0.11 (gap +0.17, p=0.625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.00 |
| goal_recog | 0.11 |
| insight_generic | 0.11 |
| insight_global | 0.11 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.31 |
| goal_recog | 0.38 |
| insight_generic | 0.31 |
| insight_global | 0.32 |
| predicate_relax | 0.31 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.50 | 0.42 | 0.42 | 0.42 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.50 | 0.42 | 0.33 | 0.33 | 0.33 |
| ('GP', 'insight_generic') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 54.00 | 0.97 | 0.00 | 0.19 | 0.00 | 0.27 | 0.07 | 0.95 |
| current | 54.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 90.00 | 0.98 | 0.00 | 0.18 | 0.00 | 0.26 | 0.03 | 0.95 |
| insight_generic | 90.00 | 0.80 | 0.00 | 0.57 | 0.31 | 0.70 | 0.27 | 0.92 |
| insight_global | 90.00 | 0.80 | 0.00 | 0.57 | 0.31 | 0.70 | 0.27 | 0.92 |
| predicate_relax | 54.00 | 1.00 | 0.00 | 0.56 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 90.00 | 1.00 | 0.00 | 0.95 | 0.00 | 0.95 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.33 | 0.65 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.02 | 0.18 | 0.81 |
| insight_generic | 0.05 | 0.27 | 0.67 |
| insight_global | 0.05 | 0.66 | 0.29 |
| predicate_relax | 0.00 | 0.06 | 0.94 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       313    0.038      0.422

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

