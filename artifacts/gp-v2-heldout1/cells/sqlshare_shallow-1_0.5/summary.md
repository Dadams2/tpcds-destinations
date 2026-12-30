# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory attention_belief 0.63 vs best reference insight_generic 0.20 (gap +0.43, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.00 |
| goal_recog | 0.60 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.00 |
| goal_recog | 0.60 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.44 |
| goal_recog | 0.74 |
| insight_generic | 0.22 |
| insight_global | 0.46 |
| predicate_relax | 0.44 |
| random | 0.16 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.60 | 0.40 | 0.80 | 1.00 | 1.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 |
| ('GP', 'insight_generic') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| ('GP', 'insight_global') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 17.00 | 0.08 | 1.00 | 0.14 | 0.88 | 0.29 | 0.77 | 0.97 |
| current | 17.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 21.00 | 0.72 | 0.00 | 0.08 | 0.30 | 0.22 | 0.57 | 1.00 |
| insight_generic | 21.00 | 0.60 | 0.60 | 0.62 | 0.30 | 1.00 | 0.14 | 1.00 |
| insight_global | 21.00 | 0.60 | 0.60 | 0.62 | 0.30 | 1.00 | 0.14 | 1.00 |
| predicate_relax | 17.00 | 1.00 | 0.00 | 0.15 | 0.00 | 0.23 | 0.00 | 1.00 |
| random | 21.00 | 1.00 | 0.00 | 0.86 | 0.00 | 0.86 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.25 | 0.56 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.14 | 0.27 | 0.59 |
| insight_generic | 0.03 | 0.12 | 0.85 |
| insight_global | 0.03 | 0.96 | 0.01 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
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
    GP   NaN       300     0.04       0.24

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

