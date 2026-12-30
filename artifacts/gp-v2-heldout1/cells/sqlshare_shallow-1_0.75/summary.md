# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory attention_belief 1.00 vs best reference current 0.29 (gap +0.71, p=0.0625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.29 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.29 |
| random | 0.14 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.25 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.25 |
| random | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| current | 0.50 |
| goal_recog | 0.86 |
| insight_generic | 0.29 |
| insight_global | 0.17 |
| predicate_relax | 0.51 |
| random | 0.44 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'goal_recog') | 0.88 | 0.88 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'random') | 0.12 | 0.12 | 0.25 | 0.25 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 16.00 | 0.00 | 1.00 | 0.28 | 1.00 | 0.32 | 1.00 | 0.55 |
| current | 16.00 | 0.52 | 0.75 | 1.00 | 0.38 | 1.00 | 0.25 | 1.00 |
| goal_recog | 16.00 | 0.15 | 0.75 | 0.70 | 0.88 | 0.97 | 0.94 | 0.97 |
| insight_generic | 16.00 | 1.00 | 0.00 | 0.25 | 0.00 | 1.00 | 0.00 | 1.00 |
| insight_global | 16.00 | 1.00 | 0.00 | 0.25 | 0.00 | 0.83 | 0.00 | 1.00 |
| predicate_relax | 16.00 | 0.70 | 0.50 | 1.00 | 0.38 | 1.00 | 0.25 | 1.00 |
| random | 16.00 | 0.61 | 0.50 | 0.88 | 0.25 | 0.88 | 0.19 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.26 | 0.19 | 0.55 |
| current | 0.25 | 0.00 | 0.75 |
| goal_recog | 0.25 | 0.15 | 0.60 |
| insight_generic | 0.00 | 0.33 | 0.68 |
| insight_global | 0.00 | 0.88 | 0.12 |
| predicate_relax | 0.17 | 0.00 | 0.83 |
| random | 0.05 | 0.06 | 0.89 |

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
    GP   NaN       450    0.044      0.266

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

