# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=14 sessions; best trajectory goal_recog 0.77 vs best reference current 0.29 (gap +0.48, p=0.0156); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.21 |
| goal_recog | 0.71 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.29 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.28 |
| goal_recog | 0.72 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.28 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| current | 0.51 |
| goal_recog | 0.69 |
| insight_generic | 0.25 |
| insight_global | 0.22 |
| predicate_relax | 0.50 |
| random | 0.41 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.72 | 0.61 | 0.56 | 0.67 |
| ('GP', 'current') | 0.28 | 0.33 | 0.28 | 0.22 | 0.28 |
| ('GP', 'goal_recog') | 0.67 | 0.78 | 0.72 | 0.67 | 0.72 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.33 | 0.39 | 0.28 | 0.28 | 0.28 |
| ('GP', 'random') | 0.06 | 0.06 | 0.06 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 46.00 | 0.10 | 0.92 | 0.20 | 0.96 | 0.46 | 0.74 | 0.99 |
| current | 46.00 | 0.65 | 0.50 | 1.00 | 0.35 | 1.00 | 0.41 | 1.00 |
| goal_recog | 54.00 | 0.17 | 0.86 | 0.56 | 0.70 | 0.64 | 0.81 | 0.99 |
| insight_generic | 54.00 | 1.00 | 0.00 | 0.19 | 0.00 | 0.28 | 0.00 | 1.00 |
| insight_global | 54.00 | 1.00 | 0.00 | 0.19 | 0.00 | 0.28 | 0.00 | 0.88 |
| predicate_relax | 46.00 | 0.33 | 0.83 | 1.00 | 0.61 | 1.00 | 0.48 | 1.00 |
| random | 54.00 | 0.93 | 0.14 | 0.84 | 0.07 | 0.84 | 0.06 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.34 | 0.30 | 0.36 |
| current | 0.41 | 0.00 | 0.59 |
| goal_recog | 0.49 | 0.22 | 0.28 |
| insight_generic | 0.00 | 0.53 | 0.47 |
| insight_global | 0.00 | 0.78 | 0.22 |
| predicate_relax | 0.50 | 0.00 | 0.50 |
| random | 0.01 | 0.06 | 0.93 |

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
    GP   NaN       294    0.133      0.476

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

