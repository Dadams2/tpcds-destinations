# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory attention_belief 0.43 vs best reference insight_global 0.29 (gap +0.14, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.00 |
| goal_recog | 0.43 |
| insight_generic | 0.14 |
| insight_global | 0.29 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.14 |
| goal_recog | 0.71 |
| insight_generic | 0.14 |
| insight_global | 0.29 |
| predicate_relax | 0.14 |
| random | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.49 |
| goal_recog | 0.66 |
| insight_generic | 0.24 |
| insight_global | 0.50 |
| predicate_relax | 0.34 |
| random | 0.49 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.43 | 0.43 | 0.43 | 0.57 | 0.71 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 |
| ('GP', 'goal_recog') | 0.43 | 0.43 | 0.43 | 0.57 | 0.71 |
| ('GP', 'insight_generic') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'insight_global') | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.14 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 16.00 | 0.73 | 0.00 | 0.23 | 0.38 | 0.26 | 0.44 | 0.73 |
| current | 16.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 24.00 | 0.72 | 0.33 | 0.18 | 0.33 | 0.54 | 0.29 | 0.99 |
| insight_generic | 24.00 | 0.95 | 0.00 | 0.74 | 0.00 | 0.74 | 0.17 | 1.00 |
| insight_global | 24.00 | 0.77 | 0.33 | 0.74 | 0.17 | 0.74 | 0.25 | 0.80 |
| predicate_relax | 16.00 | 1.00 | 0.00 | 0.11 | 0.00 | 0.40 | 0.00 | 1.00 |
| random | 24.00 | 1.00 | 0.00 | 0.96 | 0.00 | 0.96 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.42 | 0.39 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.14 | 0.30 | 0.56 |
| insight_generic | 0.03 | 0.26 | 0.71 |
| insight_global | 0.05 | 0.79 | 0.16 |
| predicate_relax | 0.00 | 0.32 | 0.68 |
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
    GP   NaN       300    0.023      0.393

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

