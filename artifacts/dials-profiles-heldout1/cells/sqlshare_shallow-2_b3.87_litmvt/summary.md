# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog 0.46 vs best reference current 0.12 (gap +0.33, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.20 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.20 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.30 |
| goal_recog | 0.38 |
| insight_generic | 0.08 |
| insight_global | 0.15 |
| predicate_relax | 0.15 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.60 | 0.60 | 0.60 | 0.60 | 0.80 |
| ('GP', 'current') | 0.40 | 0.40 | 0.20 | 0.20 | 0.20 |
| ('GP', 'goal_recog') | 0.60 | 0.60 | 0.80 | 0.80 | 1.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.40 | 0.40 | 0.40 | 0.20 | 0.20 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 7.00 | 0.36 | 0.50 | 0.12 | 0.75 | 0.28 | 0.43 | 0.81 |
| current | 7.00 | 0.63 | 0.50 | 1.00 | 0.25 | 1.00 | 0.14 | 1.00 |
| goal_recog | 8.00 | 0.21 | 1.00 | 0.16 | 0.75 | 0.28 | 0.50 | 0.96 |
| insight_generic | 8.00 | 1.00 | 0.00 | 0.45 | 0.00 | 1.00 | 0.00 | 1.00 |
| insight_global | 8.00 | 1.00 | 0.00 | 0.45 | 0.00 | 0.79 | 0.00 | 0.89 |
| predicate_relax | 7.00 | 0.52 | 0.50 | 0.16 | 0.50 | 1.00 | 0.29 | 1.00 |
| random | 8.00 | 1.00 | 0.00 | 0.96 | 0.00 | 0.96 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.17 | 0.71 |
| current | 0.14 | 0.00 | 0.86 |
| goal_recog | 0.23 | 0.15 | 0.62 |
| insight_generic | 0.00 | 0.28 | 0.72 |
| insight_global | 0.00 | 0.95 | 0.05 |
| predicate_relax | 0.12 | 0.00 | 0.88 |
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
    GP   NaN       290    0.017       0.59

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

