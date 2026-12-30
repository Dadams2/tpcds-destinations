# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory goal_recog 0.50 vs best reference insight_generic 0.50 (gap +0.00, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.50 |
| insight_global | 0.50 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.50 |
| goal_recog | 1.00 |
| insight_generic | 0.50 |
| insight_global | 0.50 |
| predicate_relax | 0.50 |
| random | 0.50 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.40 |
| goal_recog | 0.65 |
| insight_generic | 0.25 |
| insight_global | 0.65 |
| predicate_relax | 0.45 |
| random | 0.10 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.50 | 1.00 | 1.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.50 | 0.50 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 0.50 | 1.00 | 1.00 |
| ('GP', 'insight_generic') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'insight_global') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.50 | 0.50 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.50 | 0.50 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2.00 | 0.00 | 1.00 | 0.14 | 1.00 | 0.14 | 1.00 | 0.15 |
| current | 2.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 5.00 | 0.13 | 1.00 | 0.17 | 1.00 | 0.17 | 0.60 | 0.84 |
| insight_generic | 5.00 | 0.71 | 0.00 | 0.33 | 0.00 | 0.33 | 0.60 | 0.33 |
| insight_global | 5.00 | 0.71 | 0.00 | 0.33 | 0.00 | 0.33 | 0.60 | 0.33 |
| predicate_relax | 2.00 | 1.00 | 0.00 | 0.11 | 0.00 | 0.11 | 0.00 | 0.21 |
| random | 5.00 | 1.00 | 0.00 | 0.95 | 0.00 | 0.95 | 0.00 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.20 | 0.60 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.20 | 0.20 | 0.60 |
| insight_generic | 0.12 | 0.28 | 0.60 |
| insight_global | 0.12 | 0.88 | 0.00 |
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
    GP   NaN       300    0.007      0.393

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

