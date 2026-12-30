# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory attention_belief 0.47 vs best reference current 0.29 (gap +0.18, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.50 |
| goal_recog | 0.75 |
| insight_generic | 0.00 |
| insight_global | 0.25 |
| predicate_relax | 0.50 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.50 |
| goal_recog | 0.75 |
| insight_generic | 0.00 |
| insight_global | 0.25 |
| predicate_relax | 0.50 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.57 |
| goal_recog | 0.78 |
| insight_generic | 0.38 |
| insight_global | 0.53 |
| predicate_relax | 0.68 |
| random | 0.45 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.50 | 0.25 | 0.50 | 1.00 |
| ('GP', 'current') | 0.25 | 0.25 | 0.25 | 0.25 | 0.50 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 0.50 | 0.50 | 0.75 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'predicate_relax') | 0.25 | 0.25 | 0.25 | 0.25 | 0.50 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 9.00 | 0.04 | 1.00 | 0.05 | 1.00 | 0.05 | 0.78 | 0.54 |
| current | 9.00 | 0.69 | 0.50 | 1.00 | 0.50 | 1.00 | 0.22 | 1.00 |
| goal_recog | 21.00 | 0.66 | 0.20 | 0.36 | 0.50 | 0.41 | 0.33 | 0.95 |
| insight_generic | 21.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.31 | 0.00 | 1.00 |
| insight_global | 21.00 | 0.72 | 0.00 | 0.12 | 0.40 | 0.31 | 0.33 | 1.00 |
| predicate_relax | 9.00 | 0.69 | 0.50 | 0.37 | 0.50 | 1.00 | 0.22 | 1.00 |
| random | 21.00 | 1.00 | 0.00 | 0.97 | 0.00 | 0.97 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.51 | 0.18 | 0.31 |
| current | 0.22 | 0.00 | 0.78 |
| goal_recog | 0.19 | 0.08 | 0.73 |
| insight_generic | 0.00 | 0.26 | 0.74 |
| insight_global | 0.07 | 0.64 | 0.29 |
| predicate_relax | 0.12 | 0.00 | 0.88 |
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
    GP   NaN       450    0.009      0.391

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

