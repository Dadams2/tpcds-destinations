# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=10 sessions; best trajectory goal_recog 0.75 vs best reference current 0.10 (gap +0.65, p=0.0156); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.70 |
| current | 0.10 |
| goal_recog | 0.80 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.20 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.14 |
| goal_recog | 0.86 |
| insight_generic | 0.00 |
| insight_global | 0.07 |
| predicate_relax | 0.21 |
| random | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.50 |
| goal_recog | 0.72 |
| insight_generic | 0.15 |
| insight_global | 0.15 |
| predicate_relax | 0.57 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.71 | 0.71 | 0.93 | 1.00 | 1.00 |
| ('GP', 'current') | 0.07 | 0.07 | 0.07 | 0.14 | 0.14 |
| ('GP', 'goal_recog') | 0.79 | 0.79 | 0.86 | 0.86 | 0.86 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.07 | 0.07 | 0.21 | 0.21 | 0.21 |
| ('GP', 'random') | 0.00 | 0.00 | 0.14 | 0.14 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 13.00 | 0.07 | 1.00 | 0.09 | 0.83 | 0.25 | 0.85 | 0.91 |
| current | 13.00 | 0.87 | 0.33 | 1.00 | 0.17 | 1.00 | 0.08 | 1.00 |
| goal_recog | 16.00 | 0.55 | 0.25 | 0.69 | 0.50 | 0.90 | 0.75 | 0.99 |
| insight_generic | 16.00 | 1.00 | 0.00 | 0.35 | 0.00 | 0.50 | 0.00 | 0.92 |
| insight_global | 16.00 | 1.00 | 0.00 | 0.35 | 0.00 | 0.50 | 0.00 | 0.92 |
| predicate_relax | 13.00 | 0.75 | 0.33 | 1.00 | 0.33 | 1.00 | 0.15 | 1.00 |
| random | 16.00 | 1.00 | 0.00 | 0.89 | 0.00 | 0.89 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.32 | 0.23 | 0.45 |
| current | 0.08 | 0.00 | 0.92 |
| goal_recog | 0.31 | 0.19 | 0.50 |
| insight_generic | 0.00 | 0.50 | 0.50 |
| insight_global | 0.00 | 0.78 | 0.23 |
| predicate_relax | 0.10 | 0.00 | 0.90 |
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
    GP   NaN       161    0.149      0.496

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

