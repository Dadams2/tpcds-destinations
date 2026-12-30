# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=15 sessions; best trajectory goal_recog 0.18 vs best reference insight_global 0.07 (gap +0.11, p=0.133); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.07 |
| current | 0.00 |
| goal_recog | 0.13 |
| insight_generic | 0.00 |
| insight_global | 0.07 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.06 |
| goal_recog | 0.22 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.11 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.29 |
| goal_recog | 0.45 |
| insight_generic | 0.19 |
| insight_global | 0.26 |
| predicate_relax | 0.29 |
| random | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.28 | 0.28 | 0.22 | 0.22 |
| ('GP', 'current') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.39 | 0.28 | 0.22 | 0.22 | 0.22 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.06 | 0.06 | 0.06 | 0.11 | 0.11 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 65.00 | 0.71 | 0.38 | 0.14 | 0.19 | 0.21 | 0.17 | 0.97 |
| current | 65.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 126.00 | 0.97 | 0.00 | 0.23 | 0.00 | 0.54 | 0.10 | 1.00 |
| insight_generic | 126.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.38 | 0.00 | 1.00 |
| insight_global | 126.00 | 0.96 | 0.00 | 0.30 | 0.08 | 0.38 | 0.05 | 1.00 |
| predicate_relax | 65.00 | 1.00 | 0.00 | 0.49 | 0.00 | 0.86 | 0.00 | 1.00 |
| random | 126.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.04 | 0.51 | 0.44 |
| current | 0.00 | 0.12 | 0.88 |
| goal_recog | 0.03 | 0.41 | 0.56 |
| insight_generic | 0.00 | 0.42 | 0.57 |
| insight_global | 0.01 | 0.82 | 0.17 |
| predicate_relax | 0.00 | 0.16 | 0.84 |
| random | 0.00 | 0.07 | 0.93 |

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
    GP   NaN       161    0.112      0.244

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

