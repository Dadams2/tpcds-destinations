# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory attention_belief 0.39 vs best reference insight_generic 0.14 (gap +0.25, p=0.375); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.00 |
| goal_recog | 0.14 |
| insight_generic | 0.14 |
| insight_global | 0.14 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.10 |
| goal_recog | 0.60 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.10 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.53 |
| goal_recog | 0.53 |
| insight_generic | 0.34 |
| insight_global | 0.33 |
| predicate_relax | 0.53 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.60 | 0.60 | 0.50 | 0.60 | 0.80 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 0.40 | 0.50 | 0.60 |
| ('GP', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 55.00 | 0.51 | 0.57 | 0.18 | 0.50 | 0.29 | 0.27 | 0.97 |
| current | 55.00 | 0.85 | 0.07 | 1.00 | 0.21 | 1.00 | 0.20 | 1.00 |
| goal_recog | 78.00 | 0.96 | 0.00 | 0.19 | 0.00 | 0.22 | 0.08 | 0.95 |
| insight_generic | 78.00 | 0.62 | 0.00 | 0.40 | 0.46 | 0.70 | 0.64 | 0.92 |
| insight_global | 78.00 | 0.62 | 0.00 | 0.40 | 0.46 | 0.70 | 0.64 | 0.92 |
| predicate_relax | 55.00 | 0.69 | 0.36 | 0.56 | 0.18 | 1.00 | 0.20 | 1.00 |
| random | 78.00 | 0.98 | 0.00 | 0.95 | 0.03 | 0.95 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.10 | 0.68 |
| current | 0.20 | 0.00 | 0.80 |
| goal_recog | 0.06 | 0.05 | 0.89 |
| insight_generic | 0.13 | 0.28 | 0.59 |
| insight_global | 0.13 | 0.39 | 0.48 |
| predicate_relax | 0.20 | 0.00 | 0.80 |
| random | 0.01 | 0.01 | 0.98 |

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
    GP   NaN       313    0.032      0.672

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

