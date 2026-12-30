# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory predicate_relax 0.17 vs best reference current 0.00 (gap +0.17, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.50 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.25 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.50 |
| random | 0.25 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.20 |
| goal_recog | 0.20 |
| insight_generic | 0.25 |
| insight_global | 0.15 |
| predicate_relax | 0.65 |
| random | 0.10 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.25 | 0.25 | 0.25 | 0.50 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('GP', 'goal_recog') | 0.25 | 0.25 | 0.25 | 0.25 | 0.50 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.50 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5.00 | 1.00 | 0.00 | 0.57 | 0.00 | 0.58 | 0.00 | 0.68 |
| current | 11.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 17.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.73 | 0.00 | 0.97 |
| insight_generic | 17.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.39 | 0.00 | 0.39 |
| insight_global | 17.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.39 | 0.00 | 0.39 |
| predicate_relax | 11.00 | 0.53 | 0.67 | 0.82 | 0.67 | 0.82 | 0.36 | 1.00 |
| random | 17.00 | 1.00 | 0.00 | 0.79 | 0.00 | 0.79 | 0.00 | 0.97 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.00 | 0.72 | 0.28 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.00 | 0.47 | 0.53 |
| insight_generic | 0.00 | 0.40 | 0.60 |
| insight_global | 0.00 | 1.00 | 0.00 |
| predicate_relax | 0.14 | 0.03 | 0.83 |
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
    GP   NaN       450    0.009       0.14

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

