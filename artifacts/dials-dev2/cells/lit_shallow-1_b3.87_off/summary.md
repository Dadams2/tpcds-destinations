# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=63 sessions; best trajectory attention_belief 0.39 vs best reference insight_global 0.13 (gap +0.26, p=9.83e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.11 |
| goal_recog | 0.16 |
| insight_generic | 0.08 |
| insight_global | 0.13 |
| predicate_relax | 0.13 |
| random | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.12 |
| goal_recog | 0.29 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.21 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.35 |
| goal_recog | 0.35 |
| insight_generic | 0.30 |
| insight_global | 0.32 |
| predicate_relax | 0.41 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.52 | 0.52 | 0.51 | 0.66 |
| ('GP', 'current') | 0.07 | 0.08 | 0.10 | 0.11 | 0.11 |
| ('GP', 'goal_recog') | 0.25 | 0.27 | 0.30 | 0.26 | 0.29 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.07 | 0.07 | 0.18 | 0.16 | 0.18 |
| ('GP', 'random') | 0.00 | 0.00 | 0.04 | 0.06 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 397.00 | 0.41 | 0.67 | 0.18 | 0.54 | 0.35 | 0.46 | 1.00 |
| current | 402.00 | 0.91 | 0.09 | 1.00 | 0.10 | 1.00 | 0.12 | 1.00 |
| goal_recog | 466.00 | 0.81 | 0.22 | 0.45 | 0.16 | 0.71 | 0.18 | 1.00 |
| insight_generic | 466.00 | 0.93 | 0.04 | 0.17 | 0.11 | 0.52 | 0.07 | 1.00 |
| insight_global | 466.00 | 0.92 | 0.04 | 0.17 | 0.14 | 0.52 | 0.10 | 1.00 |
| predicate_relax | 402.00 | 0.81 | 0.20 | 0.20 | 0.17 | 0.43 | 0.15 | 1.00 |
| random | 466.00 | 0.97 | 0.02 | 0.79 | 0.04 | 0.79 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.39 | 0.42 |
| current | 0.12 | 0.01 | 0.87 |
| goal_recog | 0.07 | 0.34 | 0.59 |
| insight_generic | 0.01 | 0.48 | 0.51 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.06 | 0.08 | 0.86 |
| random | 0.01 | 0.04 | 0.95 |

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
    GP   NaN       161    0.565      0.557

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

