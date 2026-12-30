# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.67 vs best reference current 0.00 (gap +0.67, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.00 |
| goal_recog | 0.67 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.00 |
| goal_recog | 0.67 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.70 |
| goal_recog | 0.73 |
| insight_generic | 0.10 |
| insight_global | 0.07 |
| predicate_relax | 0.70 |
| random | 0.47 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5.00 | 0.04 | 1.00 | 0.03 | 1.00 | 0.33 | 0.80 | 0.42 |
| current | 5.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 5.00 | 0.04 | 1.00 | 0.51 | 1.00 | 0.51 | 0.80 | 0.78 |
| insight_generic | 5.00 | 1.00 | 0.00 | 0.21 | 0.00 | 1.00 | 0.00 | 1.00 |
| insight_global | 5.00 | 1.00 | 0.00 | 0.21 | 0.00 | 0.89 | 0.00 | 0.89 |
| predicate_relax | 5.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 5.00 | 1.00 | 0.00 | 0.76 | 0.00 | 0.76 | 0.00 | 0.76 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.40 | 0.32 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.28 | 0.40 | 0.32 |
| insight_generic | 0.00 | 0.08 | 0.92 |
| insight_global | 0.00 | 0.52 | 0.48 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
| random | 0.00 | 0.08 | 0.92 |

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
    GP   NaN       450    0.007      0.128

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

