# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=36 sessions; best trajectory goal_recog 0.35 vs best reference current 0.04 (gap +0.30, p=4.01e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.03 |
| goal_recog | 0.42 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.08 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.08 |
| goal_recog | 0.47 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.25 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.42 |
| goal_recog | 0.64 |
| insight_generic | 0.24 |
| insight_global | 0.25 |
| predicate_relax | 0.45 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.22 | 0.19 | 0.39 | 0.42 |
| ('GP', 'current') | 0.03 | 0.03 | 0.03 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.22 | 0.31 | 0.36 | 0.47 | 0.47 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.03 | 0.14 | 0.08 | 0.08 | 0.17 |
| ('GP', 'random') | 0.00 | 0.03 | 0.06 | 0.00 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 233.00 | 0.30 | 0.78 | 0.02 | 0.76 | 0.16 | 0.44 | 0.98 |
| current | 235.00 | 0.95 | 0.00 | 1.00 | 0.08 | 1.00 | 0.06 | 1.00 |
| goal_recog | 573.00 | 0.51 | 0.58 | 0.07 | 0.49 | 0.34 | 0.31 | 1.00 |
| insight_generic | 573.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.61 | 0.00 | 1.00 |
| insight_global | 573.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.61 | 0.00 | 1.00 |
| predicate_relax | 235.00 | 0.74 | 0.30 | 0.24 | 0.28 | 1.00 | 0.18 | 1.00 |
| random | 573.00 | 0.98 | 0.01 | 0.98 | 0.01 | 0.98 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.31 | 0.40 |
| current | 0.06 | 0.01 | 0.93 |
| goal_recog | 0.16 | 0.31 | 0.53 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.00 | 0.82 | 0.18 |
| predicate_relax | 0.15 | 0.04 | 0.81 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       161    0.224      0.611

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

