# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory attention_belief 0.25 vs best reference current 0.15 (gap +0.10, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.25 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.50 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.25 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.50 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.40 |
| goal_recog | 0.25 |
| insight_generic | 0.12 |
| insight_global | 0.10 |
| predicate_relax | 0.50 |
| random | 0.18 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.25 | 0.00 | 0.25 | 0.50 |
| ('GP', 'current') | 0.25 | 0.25 | 0.00 | 0.25 | 0.25 |
| ('GP', 'goal_recog') | 0.50 | 0.25 | 0.00 | 0.25 | 0.25 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.25 | 0.25 | 0.00 | 0.25 | 0.25 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 33.00 | 0.51 | 0.75 | 0.21 | 0.38 | 0.31 | 0.21 | 0.91 |
| current | 33.00 | 0.72 | 0.38 | 1.00 | 0.19 | 1.00 | 0.09 | 1.00 |
| goal_recog | 36.00 | 0.98 | 0.00 | 0.00 | 0.00 | 0.10 | 0.11 | 0.85 |
| insight_generic | 36.00 | 1.00 | 0.00 | 0.07 | 0.00 | 0.07 | 0.00 | 0.89 |
| insight_global | 36.00 | 1.00 | 0.00 | 0.07 | 0.00 | 0.07 | 0.00 | 0.89 |
| predicate_relax | 33.00 | 0.77 | 0.38 | 0.11 | 0.19 | 0.45 | 0.15 | 1.00 |
| random | 36.00 | 0.98 | 0.00 | 0.85 | 0.06 | 0.85 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.50 | 0.37 |
| current | 0.09 | 0.00 | 0.91 |
| goal_recog | 0.06 | 0.41 | 0.53 |
| insight_generic | 0.00 | 0.52 | 0.48 |
| insight_global | 0.00 | 0.96 | 0.04 |
| predicate_relax | 0.09 | 0.12 | 0.79 |
| random | 0.01 | 0.03 | 0.97 |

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
    GP   NaN        95    0.063      0.272

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

