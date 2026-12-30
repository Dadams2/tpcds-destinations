# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=64 sessions; best trajectory attention_belief 0.35 vs best reference insight_global 0.11 (gap +0.24, p=5.31e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.11 |
| goal_recog | 0.19 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.19 |
| random | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.11 |
| goal_recog | 0.34 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.24 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.33 |
| goal_recog | 0.35 |
| insight_generic | 0.29 |
| insight_global | 0.31 |
| predicate_relax | 0.42 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.43 | 0.49 | 0.47 | 0.47 | 0.68 |
| ('GP', 'current') | 0.07 | 0.08 | 0.07 | 0.08 | 0.11 |
| ('GP', 'goal_recog') | 0.23 | 0.27 | 0.35 | 0.31 | 0.32 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.18 | 0.19 | 0.23 |
| ('GP', 'random') | 0.01 | 0.00 | 0.04 | 0.04 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 308.00 | 0.54 | 0.57 | 0.21 | 0.42 | 0.38 | 0.38 | 1.00 |
| current | 317.00 | 0.93 | 0.09 | 1.00 | 0.07 | 1.00 | 0.07 | 1.00 |
| goal_recog | 366.00 | 0.73 | 0.30 | 0.49 | 0.25 | 0.75 | 0.22 | 1.00 |
| insight_generic | 366.00 | 0.94 | 0.05 | 0.29 | 0.07 | 0.59 | 0.06 | 1.00 |
| insight_global | 366.00 | 0.91 | 0.08 | 0.29 | 0.10 | 0.59 | 0.08 | 1.00 |
| predicate_relax | 317.00 | 0.83 | 0.14 | 0.18 | 0.13 | 0.44 | 0.15 | 1.00 |
| random | 366.00 | 0.98 | 0.02 | 0.81 | 0.01 | 0.81 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.43 | 0.42 |
| current | 0.07 | 0.04 | 0.89 |
| goal_recog | 0.09 | 0.39 | 0.53 |
| insight_generic | 0.01 | 0.41 | 0.57 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.05 | 0.07 | 0.88 |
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
    GP   NaN       161    0.571      0.567

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

