# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=9 sessions; best trajectory attention_belief 0.82 vs best reference current 0.50 (gap +0.33, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.89 |
| current | 0.56 |
| goal_recog | 0.67 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.44 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.91 |
| current | 0.55 |
| goal_recog | 0.73 |
| insight_generic | 0.00 |
| insight_global | 0.09 |
| predicate_relax | 0.45 |
| random | 0.09 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.87 |
| current | 0.62 |
| goal_recog | 0.68 |
| insight_generic | 0.29 |
| insight_global | 0.20 |
| predicate_relax | 0.61 |
| random | 0.53 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.82 | 0.82 | 0.73 | 0.91 | 0.91 |
| ('GP', 'current') | 0.46 | 0.46 | 0.36 | 0.55 | 0.55 |
| ('GP', 'goal_recog') | 0.82 | 0.82 | 0.73 | 0.73 | 0.73 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.55 | 0.46 | 0.46 | 0.55 | 0.46 |
| ('GP', 'random') | 0.09 | 0.18 | 0.09 | 0.09 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 53.00 | 0.07 | 1.00 | 0.30 | 1.00 | 0.32 | 0.87 | 0.90 |
| current | 53.00 | 0.39 | 0.46 | 1.00 | 0.54 | 1.00 | 0.51 | 1.00 |
| goal_recog | 55.00 | 0.39 | 0.79 | 0.26 | 0.39 | 0.34 | 0.58 | 0.97 |
| insight_generic | 55.00 | 1.00 | 0.00 | 0.38 | 0.00 | 0.38 | 0.00 | 1.00 |
| insight_global | 55.00 | 1.00 | 0.00 | 0.38 | 0.00 | 0.38 | 0.00 | 0.88 |
| predicate_relax | 53.00 | 0.39 | 0.69 | 0.12 | 0.69 | 1.00 | 0.51 | 1.00 |
| random | 55.00 | 0.79 | 0.14 | 0.84 | 0.18 | 0.84 | 0.14 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.58 | 0.21 | 0.21 |
| current | 0.51 | 0.00 | 0.49 |
| goal_recog | 0.38 | 0.30 | 0.32 |
| insight_generic | 0.00 | 0.46 | 0.54 |
| insight_global | 0.00 | 0.92 | 0.08 |
| predicate_relax | 0.23 | 0.04 | 0.73 |
| random | 0.03 | 0.01 | 0.96 |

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
    GP   NaN       294    0.078      0.329

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

