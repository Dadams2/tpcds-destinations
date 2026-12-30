# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 1.00 vs best reference current 0.33 (gap +0.67, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.33 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.33 |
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
| attention_belief | 0.77 |
| current | 0.60 |
| goal_recog | 0.77 |
| insight_generic | 0.13 |
| insight_global | 0.20 |
| predicate_relax | 0.60 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.25 | 0.25 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 4.00 | 0.00 | 1.00 | 0.03 | 1.00 | 0.20 | 1.00 | 0.47 |
| current | 4.00 | 0.58 | 0.00 | 1.00 | 0.50 | 1.00 | 0.50 | 1.00 |
| goal_recog | 4.00 | 0.00 | 1.00 | 0.80 | 1.00 | 0.96 | 1.00 | 0.96 |
| insight_generic | 4.00 | 1.00 | 0.00 | 0.04 | 0.00 | 0.19 | 0.00 | 0.39 |
| insight_global | 4.00 | 1.00 | 0.00 | 0.04 | 0.00 | 0.19 | 0.00 | 0.39 |
| predicate_relax | 4.00 | 0.58 | 0.00 | 1.00 | 0.50 | 1.00 | 0.50 | 1.00 |
| random | 4.00 | 1.00 | 0.00 | 0.82 | 0.00 | 0.82 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.50 | 0.50 | 0.00 |
| current | 0.50 | 0.00 | 0.50 |
| goal_recog | 0.50 | 0.50 | 0.00 |
| insight_generic | 0.00 | 0.50 | 0.50 |
| insight_global | 0.00 | 0.70 | 0.30 |
| predicate_relax | 0.50 | 0.00 | 0.50 |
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
    GP   NaN       161    0.056      0.279

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

