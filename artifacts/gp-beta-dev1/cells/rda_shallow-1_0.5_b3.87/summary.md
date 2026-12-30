# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory goal_recog 0.92 vs best reference current 0.00 (gap +0.92, p=0.0625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.00 |
| goal_recog | 0.80 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.00 |
| goal_recog | 0.67 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.60 |
| goal_recog | 0.70 |
| insight_generic | 0.30 |
| insight_global | 0.20 |
| predicate_relax | 0.60 |
| random | 0.44 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.50 | 0.83 | 0.83 | 0.83 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 0.67 | 0.67 | 0.67 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 9.00 | 0.04 | 1.00 | 0.38 | 1.00 | 0.39 | 0.78 | 0.98 |
| current | 10.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 14.00 | 0.23 | 0.50 | 0.92 | 0.71 | 0.95 | 0.86 | 0.99 |
| insight_generic | 14.00 | 1.00 | 0.00 | 0.54 | 0.00 | 0.75 | 0.00 | 0.75 |
| insight_global | 14.00 | 1.00 | 0.00 | 0.54 | 0.00 | 0.75 | 0.00 | 0.75 |
| predicate_relax | 10.00 | 1.00 | 0.00 | 0.03 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 14.00 | 1.00 | 0.00 | 0.69 | 0.00 | 0.69 | 0.00 | 0.88 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.29 | 0.49 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.21 | 0.26 | 0.53 |
| insight_generic | 0.00 | 0.56 | 0.44 |
| insight_global | 0.00 | 0.56 | 0.44 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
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
    GP   NaN       161    0.186      0.236

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

