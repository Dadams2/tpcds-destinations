# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=20 sessions; best trajectory attention_belief 0.90 vs best reference current 0.15 (gap +0.75, p=0.000259); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.15 |
| goal_recog | 0.45 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.17 |
| goal_recog | 0.38 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.17 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.53 |
| goal_recog | 0.49 |
| insight_generic | 0.30 |
| insight_global | 0.37 |
| predicate_relax | 0.56 |
| random | 0.45 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.92 | 0.96 | 0.96 | 0.92 | 1.00 |
| ('GP', 'current') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'goal_recog') | 0.29 | 0.33 | 0.42 | 0.42 | 0.38 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.17 | 0.17 | 0.17 |
| ('GP', 'random') | 0.00 | 0.04 | 0.00 | 0.04 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 74.00 | 0.12 | 0.78 | 0.28 | 0.86 | 0.44 | 0.92 | 0.98 |
| current | 74.00 | 0.98 | 0.00 | 1.00 | 0.03 | 1.00 | 0.04 | 1.00 |
| goal_recog | 74.00 | 0.50 | 0.56 | 0.31 | 0.46 | 0.63 | 0.39 | 0.96 |
| insight_generic | 74.00 | 0.98 | 0.00 | 0.14 | 0.03 | 0.24 | 0.01 | 1.00 |
| insight_global | 74.00 | 0.98 | 0.00 | 0.14 | 0.03 | 0.24 | 0.07 | 1.00 |
| predicate_relax | 74.00 | 0.97 | 0.06 | 0.19 | 0.03 | 0.35 | 0.03 | 1.00 |
| random | 74.00 | 0.97 | 0.06 | 0.79 | 0.03 | 0.79 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.49 | 0.32 | 0.18 |
| current | 0.04 | 0.00 | 0.96 |
| goal_recog | 0.13 | 0.39 | 0.48 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.04 | 0.80 | 0.17 |
| predicate_relax | 0.01 | 0.14 | 0.86 |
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
    GP   NaN       229    0.148      0.432

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

