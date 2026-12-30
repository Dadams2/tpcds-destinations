# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory attention_belief 1.00 vs best reference current 0.00 (gap +1.00, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.00 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.50 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.50 |
| random | 0.25 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.85 |
| current | 0.70 |
| goal_recog | 0.85 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.70 |
| random | 0.75 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'random') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5.00 | 0.00 | 1.00 | 0.24 | 1.00 | 0.62 | 1.00 | 0.71 |
| current | 5.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 5.00 | 0.00 | 1.00 | 0.79 | 1.00 | 0.93 | 1.00 | 0.98 |
| insight_generic | 5.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.43 | 0.00 | 0.43 |
| insight_global | 5.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.43 | 0.00 | 0.43 |
| predicate_relax | 5.00 | 1.00 | 0.00 | 0.03 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 5.00 | 1.00 | 0.00 | 0.58 | 0.00 | 0.58 | 0.00 | 0.78 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.32 | 0.20 | 0.48 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.32 | 0.24 | 0.44 |
| insight_generic | 0.00 | 0.48 | 0.52 |
| insight_global | 0.00 | 1.00 | 0.00 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
| random | 0.00 | 0.00 | 1.00 |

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
    GP   NaN       294    0.068      0.132

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

