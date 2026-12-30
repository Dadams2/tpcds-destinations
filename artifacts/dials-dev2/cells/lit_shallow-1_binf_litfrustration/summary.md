# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=21 sessions; best trajectory attention_belief 0.30 vs best reference current 0.13 (gap +0.17, p=0.0312); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.10 |
| goal_recog | 0.24 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.14 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.84 |
| current | 0.22 |
| goal_recog | 0.69 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.31 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.25 |
| goal_recog | 0.36 |
| insight_generic | 0.25 |
| insight_global | 0.23 |
| predicate_relax | 0.35 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.50 | 0.78 | 0.78 | 0.84 |
| ('GP', 'current') | 0.19 | 0.19 | 0.25 | 0.19 | 0.22 |
| ('GP', 'goal_recog') | 0.34 | 0.34 | 0.56 | 0.59 | 0.69 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.25 | 0.25 | 0.25 | 0.28 | 0.31 |
| ('GP', 'random') | 0.03 | 0.03 | 0.06 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 39.00 | 0.40 | 0.60 | 0.09 | 0.55 | 0.38 | 0.44 | 1.00 |
| current | 39.00 | 0.82 | 0.20 | 1.00 | 0.15 | 1.00 | 0.18 | 1.00 |
| goal_recog | 43.00 | 0.61 | 0.46 | 0.72 | 0.32 | 0.76 | 0.30 | 0.95 |
| insight_generic | 43.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.36 | 0.00 | 1.00 |
| insight_global | 43.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.36 | 0.00 | 1.00 |
| predicate_relax | 39.00 | 0.47 | 0.70 | 0.15 | 0.45 | 1.00 | 0.26 | 1.00 |
| random | 43.00 | 0.95 | 0.00 | 0.82 | 0.04 | 0.82 | 0.05 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.31 | 0.50 |
| current | 0.18 | 0.00 | 0.82 |
| goal_recog | 0.18 | 0.30 | 0.52 |
| insight_generic | 0.00 | 0.52 | 0.48 |
| insight_global | 0.00 | 0.86 | 0.14 |
| predicate_relax | 0.24 | 0.00 | 0.76 |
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
    GP   NaN       161    0.335      0.486

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

