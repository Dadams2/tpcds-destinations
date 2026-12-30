# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=53 sessions; best trajectory attention_belief 0.38 vs best reference insight_global 0.13 (gap +0.24, p=0.000754); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.11 |
| goal_recog | 0.21 |
| insight_generic | 0.08 |
| insight_global | 0.13 |
| predicate_relax | 0.21 |
| random | 0.06 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.11 |
| goal_recog | 0.35 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.24 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.35 |
| goal_recog | 0.33 |
| insight_generic | 0.32 |
| insight_global | 0.34 |
| predicate_relax | 0.44 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.49 | 0.49 | 0.51 | 0.51 | 0.67 |
| ('GP', 'current') | 0.08 | 0.06 | 0.08 | 0.10 | 0.11 |
| ('GP', 'goal_recog') | 0.22 | 0.25 | 0.36 | 0.30 | 0.35 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.17 | 0.19 | 0.24 |
| ('GP', 'random') | 0.02 | 0.00 | 0.05 | 0.05 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 226.00 | 0.52 | 0.55 | 0.18 | 0.42 | 0.32 | 0.39 | 1.00 |
| current | 226.00 | 0.94 | 0.09 | 1.00 | 0.05 | 1.00 | 0.07 | 1.00 |
| goal_recog | 248.00 | 0.85 | 0.10 | 0.51 | 0.18 | 0.78 | 0.19 | 1.00 |
| insight_generic | 248.00 | 0.93 | 0.08 | 0.29 | 0.07 | 0.51 | 0.08 | 1.00 |
| insight_global | 248.00 | 0.90 | 0.11 | 0.29 | 0.12 | 0.51 | 0.12 | 1.00 |
| predicate_relax | 226.00 | 0.81 | 0.18 | 0.17 | 0.14 | 0.42 | 0.15 | 1.00 |
| random | 248.00 | 0.97 | 0.03 | 0.80 | 0.02 | 0.80 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.40 | 0.43 |
| current | 0.07 | 0.04 | 0.89 |
| goal_recog | 0.10 | 0.35 | 0.55 |
| insight_generic | 0.02 | 0.46 | 0.53 |
| insight_global | 0.02 | 0.81 | 0.17 |
| predicate_relax | 0.05 | 0.07 | 0.88 |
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
    GP   NaN       161    0.503      0.555

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

