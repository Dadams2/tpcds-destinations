# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory attention_belief 0.23 vs best reference current 0.03 (gap +0.20, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.17 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.40 |
| goal_recog | 0.25 |
| insight_generic | 0.25 |
| insight_global | 0.25 |
| predicate_relax | 0.38 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.17 | 0.17 | 0.00 | 0.50 |
| ('GP', 'current') | 0.17 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.33 | 0.17 | 0.17 | 0.00 | 0.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.17 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 56.00 | 0.54 | 0.50 | 0.44 | 0.50 | 0.58 | 0.25 | 0.91 |
| current | 56.00 | 0.90 | 0.21 | 1.00 | 0.11 | 1.00 | 0.05 | 1.00 |
| goal_recog | 66.00 | 0.94 | 0.00 | 0.42 | 0.03 | 0.57 | 0.12 | 1.00 |
| insight_generic | 66.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.82 | 0.00 | 1.00 |
| insight_global | 66.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.82 | 0.00 | 1.00 |
| predicate_relax | 56.00 | 0.89 | 0.07 | 0.20 | 0.07 | 0.40 | 0.07 | 1.00 |
| random | 66.00 | 1.00 | 0.00 | 0.79 | 0.00 | 0.79 | 0.00 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.32 | 0.59 |
| current | 0.05 | 0.00 | 0.95 |
| goal_recog | 0.04 | 0.24 | 0.72 |
| insight_generic | 0.00 | 0.35 | 0.65 |
| insight_global | 0.00 | 0.87 | 0.13 |
| predicate_relax | 0.03 | 0.03 | 0.93 |
| random | 0.00 | 0.05 | 0.95 |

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
    GP   NaN       161    0.137      0.232

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

