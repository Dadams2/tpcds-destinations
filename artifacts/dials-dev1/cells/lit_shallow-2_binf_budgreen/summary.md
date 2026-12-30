# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=85 sessions; best trajectory goal_recog 0.28 vs best reference insight_global 0.07 (gap +0.21, p=3.42e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.01 |
| goal_recog | 0.39 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.21 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.04 |
| goal_recog | 0.54 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.38 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.41 |
| goal_recog | 0.59 |
| insight_generic | 0.25 |
| insight_global | 0.27 |
| predicate_relax | 0.46 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.03 | 0.12 | 0.22 | 0.24 | 0.53 |
| ('GP', 'current') | 0.00 | 0.00 | 0.04 | 0.01 | 0.03 |
| ('GP', 'goal_recog') | 0.09 | 0.23 | 0.37 | 0.40 | 0.53 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.00 | 0.07 | 0.16 | 0.18 | 0.39 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 266.00 | 0.28 | 0.89 | 0.14 | 0.74 | 0.37 | 0.43 | 1.00 |
| current | 266.00 | 0.98 | 0.00 | 1.00 | 0.04 | 1.00 | 0.03 | 1.00 |
| goal_recog | 684.00 | 0.52 | 0.61 | 0.41 | 0.51 | 0.73 | 0.34 | 1.00 |
| insight_generic | 684.00 | 0.95 | 0.07 | 0.28 | 0.05 | 0.50 | 0.05 | 1.00 |
| insight_global | 684.00 | 0.94 | 0.07 | 0.28 | 0.09 | 0.50 | 0.09 | 1.00 |
| predicate_relax | 266.00 | 0.48 | 0.58 | 0.26 | 0.53 | 0.52 | 0.31 | 1.00 |
| random | 684.00 | 0.99 | 0.01 | 0.87 | 0.01 | 0.87 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.32 | 0.48 |
| current | 0.03 | 0.03 | 0.94 |
| goal_recog | 0.15 | 0.38 | 0.47 |
| insight_generic | 0.01 | 0.45 | 0.55 |
| insight_global | 0.02 | 0.81 | 0.17 |
| predicate_relax | 0.19 | 0.09 | 0.71 |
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
    GP   NaN       161    0.559      0.725

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

