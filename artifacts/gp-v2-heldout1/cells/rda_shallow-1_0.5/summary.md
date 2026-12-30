# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory goal_recog 0.60 vs best reference current 0.00 (gap +0.60, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.00 |
| goal_recog | 0.60 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.20 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.14 |
| goal_recog | 0.71 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.43 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.46 |
| goal_recog | 0.74 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.64 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.43 | 0.43 | 0.57 | 0.57 | 0.57 |
| ('GP', 'current') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'goal_recog') | 0.71 | 0.71 | 0.71 | 0.71 | 0.71 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.14 | 0.29 | 0.43 | 0.43 | 0.43 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5.00 | 0.50 | 1.00 | 0.35 | 0.50 | 0.39 | 0.40 | 0.61 |
| current | 12.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 12.00 | 0.42 | 0.67 | 0.21 | 0.67 | 0.27 | 0.67 | 0.94 |
| insight_generic | 12.00 | 1.00 | 0.00 | 0.64 | 0.00 | 0.64 | 0.00 | 1.00 |
| insight_global | 12.00 | 1.00 | 0.00 | 0.64 | 0.00 | 0.64 | 0.00 | 1.00 |
| predicate_relax | 12.00 | 0.69 | 0.00 | 0.93 | 0.50 | 0.93 | 0.33 | 0.93 |
| random | 12.00 | 1.00 | 0.00 | 0.68 | 0.00 | 0.85 | 0.00 | 0.95 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.48 | 0.44 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.38 | 0.17 | 0.45 |
| insight_generic | 0.00 | 0.22 | 0.78 |
| insight_global | 0.00 | 1.00 | 0.00 |
| predicate_relax | 0.09 | 0.17 | 0.74 |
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
    GP   NaN       300     0.12      0.178

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

