# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=84 sessions; best trajectory goal_recog 0.30 vs best reference insight_global 0.11 (gap +0.19, p=0.000778); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.08 |
| goal_recog | 0.43 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.15 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.07 |
| goal_recog | 0.61 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.15 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.47 |
| goal_recog | 0.58 |
| insight_generic | 0.27 |
| insight_global | 0.30 |
| predicate_relax | 0.51 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.23 | 0.27 | 0.40 | 0.47 | 0.56 |
| ('GP', 'current') | 0.02 | 0.02 | 0.04 | 0.06 | 0.07 |
| ('GP', 'goal_recog') | 0.25 | 0.28 | 0.44 | 0.52 | 0.60 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.02 | 0.02 | 0.08 | 0.13 | 0.15 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.01 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 167.00 | 0.33 | 0.79 | 0.10 | 0.73 | 0.32 | 0.51 | 0.99 |
| current | 169.00 | 0.87 | 0.19 | 1.00 | 0.17 | 1.00 | 0.13 | 1.00 |
| goal_recog | 399.00 | 0.74 | 0.31 | 0.47 | 0.24 | 0.78 | 0.26 | 1.00 |
| insight_generic | 399.00 | 0.95 | 0.06 | 0.31 | 0.07 | 0.54 | 0.05 | 1.00 |
| insight_global | 399.00 | 0.93 | 0.06 | 0.31 | 0.10 | 0.54 | 0.10 | 1.00 |
| predicate_relax | 169.00 | 0.69 | 0.29 | 0.35 | 0.33 | 0.89 | 0.22 | 1.00 |
| random | 399.00 | 0.98 | 0.02 | 0.78 | 0.01 | 0.78 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.30 | 0.42 | 0.28 |
| current | 0.13 | 0.26 | 0.61 |
| goal_recog | 0.14 | 0.54 | 0.32 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.03 | 0.78 | 0.20 |
| predicate_relax | 0.10 | 0.21 | 0.69 |
| random | 0.00 | 0.12 | 0.87 |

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
    GP   NaN       161     0.59      0.715

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

