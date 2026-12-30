# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=14 sessions; best trajectory goal_recog 0.27 vs best reference insight_generic 0.14 (gap +0.12, p=0.122); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.29 |
| insight_generic | 0.14 |
| insight_global | 0.14 |
| predicate_relax | 0.00 |
| random | 0.07 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.07 |
| current | 0.07 |
| goal_recog | 0.21 |
| insight_generic | 0.14 |
| insight_global | 0.14 |
| predicate_relax | 0.07 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.29 |
| goal_recog | 0.59 |
| insight_generic | 0.28 |
| insight_global | 0.28 |
| predicate_relax | 0.30 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.29 | 0.21 | 0.00 | 0.07 | 0.07 |
| ('GP', 'current') | 0.14 | 0.07 | 0.00 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.50 | 0.36 | 0.14 | 0.00 | 0.14 |
| ('GP', 'insight_generic') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'predicate_relax') | 0.21 | 0.14 | 0.00 | 0.07 | 0.07 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.07 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 175.00 | 0.75 | 0.39 | 0.23 | 0.27 | 0.43 | 0.15 | 0.96 |
| current | 188.00 | 0.98 | 0.00 | 1.00 | 0.00 | 1.00 | 0.05 | 1.00 |
| goal_recog | 385.00 | 0.91 | 0.06 | 0.06 | 0.09 | 0.28 | 0.18 | 0.99 |
| insight_generic | 385.00 | 0.91 | 0.00 | 0.36 | 0.00 | 0.58 | 0.21 | 1.00 |
| insight_global | 385.00 | 0.91 | 0.00 | 0.36 | 0.00 | 0.58 | 0.21 | 1.00 |
| predicate_relax | 188.00 | 0.95 | 0.06 | 0.32 | 0.05 | 0.55 | 0.07 | 1.00 |
| random | 385.00 | 0.98 | 0.03 | 0.91 | 0.02 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.49 | 0.43 |
| current | 0.05 | 0.03 | 0.92 |
| goal_recog | 0.07 | 0.36 | 0.57 |
| insight_generic | 0.04 | 0.36 | 0.60 |
| insight_global | 0.04 | 0.69 | 0.27 |
| predicate_relax | 0.03 | 0.19 | 0.79 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       313    0.112      0.182

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

