# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=66 sessions; best trajectory goal_recog 0.52 vs best reference insight_global 0.09 (gap +0.43, p=7.71e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.09 |
| goal_recog | 0.82 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.18 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| current | 0.11 |
| goal_recog | 0.85 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.23 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.46 |
| goal_recog | 0.85 |
| insight_generic | 0.25 |
| insight_global | 0.29 |
| predicate_relax | 0.50 |
| random | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.11 | 0.18 | 0.27 | 0.27 | 0.48 |
| ('GP', 'current') | 0.03 | 0.06 | 0.06 | 0.04 | 0.09 |
| ('GP', 'goal_recog') | 0.18 | 0.39 | 0.56 | 0.71 | 0.83 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.04 | 0.06 | 0.12 | 0.06 | 0.15 |
| ('GP', 'random') | 0.01 | 0.03 | 0.04 | 0.01 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 653.00 | 0.18 | 0.90 | 0.12 | 0.84 | 0.29 | 0.59 | 0.99 |
| current | 670.00 | 0.88 | 0.10 | 1.00 | 0.16 | 1.00 | 0.14 | 1.00 |
| goal_recog | 1682.00 | 0.21 | 0.90 | 0.12 | 0.80 | 0.43 | 0.55 | 1.00 |
| insight_generic | 1682.00 | 0.94 | 0.09 | 0.29 | 0.04 | 0.37 | 0.05 | 1.00 |
| insight_global | 1682.00 | 0.93 | 0.09 | 0.29 | 0.06 | 0.37 | 0.08 | 1.00 |
| predicate_relax | 670.00 | 0.76 | 0.24 | 0.21 | 0.25 | 0.44 | 0.21 | 1.00 |
| random | 1682.00 | 0.98 | 0.01 | 0.93 | 0.02 | 0.93 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.35 | 0.43 |
| current | 0.14 | 0.00 | 0.85 |
| goal_recog | 0.29 | 0.32 | 0.39 |
| insight_generic | 0.01 | 0.46 | 0.54 |
| insight_global | 0.01 | 0.80 | 0.18 |
| predicate_relax | 0.09 | 0.09 | 0.81 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       161     0.41      0.557

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

