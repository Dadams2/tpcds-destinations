# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=44 sessions; best trajectory attention_belief 0.30 vs best reference current 0.08 (gap +0.22, p=1.22e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.07 |
| goal_recog | 0.20 |
| insight_generic | 0.02 |
| insight_global | 0.07 |
| predicate_relax | 0.23 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.02 |
| goal_recog | 0.20 |
| insight_generic | 0.02 |
| insight_global | 0.07 |
| predicate_relax | 0.18 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.37 |
| goal_recog | 0.37 |
| insight_generic | 0.28 |
| insight_global | 0.27 |
| predicate_relax | 0.38 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.42 | 0.24 | 0.22 | 0.22 | 0.27 |
| ('GP', 'current') | 0.11 | 0.09 | 0.04 | 0.00 | 0.02 |
| ('GP', 'goal_recog') | 0.36 | 0.20 | 0.18 | 0.20 | 0.18 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.24 | 0.16 | 0.13 | 0.16 | 0.18 |
| ('GP', 'random') | 0.02 | 0.00 | 0.02 | 0.00 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 328.00 | 0.63 | 0.44 | 0.18 | 0.35 | 0.34 | 0.23 | 1.00 |
| current | 333.00 | 0.94 | 0.07 | 1.00 | 0.05 | 1.00 | 0.04 | 1.00 |
| goal_recog | 425.00 | 0.92 | 0.07 | 0.25 | 0.07 | 0.64 | 0.14 | 1.00 |
| insight_generic | 425.00 | 0.92 | 0.10 | 0.30 | 0.05 | 0.38 | 0.03 | 1.00 |
| insight_global | 425.00 | 0.91 | 0.10 | 0.30 | 0.09 | 0.38 | 0.05 | 1.00 |
| predicate_relax | 333.00 | 0.74 | 0.28 | 0.24 | 0.19 | 0.53 | 0.11 | 1.00 |
| random | 425.00 | 0.99 | 0.02 | 0.79 | 0.01 | 0.79 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.43 | 0.46 |
| current | 0.04 | 0.03 | 0.92 |
| goal_recog | 0.07 | 0.39 | 0.54 |
| insight_generic | 0.01 | 0.51 | 0.48 |
| insight_global | 0.01 | 0.75 | 0.24 |
| predicate_relax | 0.07 | 0.13 | 0.80 |
| random | 0.00 | 0.06 | 0.94 |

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
    GP   NaN       161    0.416      0.312

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

