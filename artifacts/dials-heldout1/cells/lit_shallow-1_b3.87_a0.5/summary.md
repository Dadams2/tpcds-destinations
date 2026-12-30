# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=105 sessions; best trajectory attention_belief 0.55 vs best reference current 0.10 (gap +0.45, p=3.82e-13); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.11 |
| goal_recog | 0.46 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.18 |
| random | 0.07 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.17 |
| goal_recog | 0.62 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.21 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.44 |
| goal_recog | 0.50 |
| insight_generic | 0.26 |
| insight_global | 0.32 |
| predicate_relax | 0.50 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.66 | 0.62 | 0.66 | 0.70 | 0.81 |
| ('GP', 'current') | 0.10 | 0.10 | 0.11 | 0.13 | 0.16 |
| ('GP', 'goal_recog') | 0.56 | 0.52 | 0.56 | 0.61 | 0.61 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.18 | 0.20 | 0.20 | 0.22 | 0.22 |
| ('GP', 'random') | 0.04 | 0.02 | 0.05 | 0.04 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 497.00 | 0.38 | 0.69 | 0.23 | 0.58 | 0.51 | 0.47 | 1.00 |
| current | 553.00 | 0.90 | 0.10 | 1.00 | 0.10 | 1.00 | 0.09 | 1.00 |
| goal_recog | 598.00 | 0.73 | 0.27 | 0.34 | 0.29 | 0.54 | 0.31 | 1.00 |
| insight_generic | 598.00 | 0.99 | 0.00 | 0.19 | 0.01 | 0.51 | 0.01 | 1.00 |
| insight_global | 598.00 | 0.98 | 0.00 | 0.19 | 0.02 | 0.51 | 0.04 | 1.00 |
| predicate_relax | 553.00 | 0.82 | 0.13 | 0.21 | 0.17 | 0.88 | 0.19 | 1.00 |
| random | 598.00 | 0.97 | 0.03 | 0.74 | 0.04 | 0.74 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.56 | 0.20 |
| current | 0.09 | 0.32 | 0.59 |
| goal_recog | 0.14 | 0.61 | 0.25 |
| insight_generic | 0.00 | 0.29 | 0.71 |
| insight_global | 0.01 | 0.58 | 0.41 |
| predicate_relax | 0.08 | 0.32 | 0.59 |
| random | 0.01 | 0.26 | 0.74 |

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
    GP   NaN       321    0.614      0.574

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

