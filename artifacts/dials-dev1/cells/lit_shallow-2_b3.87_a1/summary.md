# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=67 sessions; best trajectory goal_recog 0.23 vs best reference insight_global 0.13 (gap +0.10, p=0.068); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.06 |
| goal_recog | 0.36 |
| insight_generic | 0.09 |
| insight_global | 0.13 |
| predicate_relax | 0.10 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.07 |
| goal_recog | 0.60 |
| insight_generic | 0.09 |
| insight_global | 0.13 |
| predicate_relax | 0.11 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.44 |
| goal_recog | 0.49 |
| insight_generic | 0.28 |
| insight_global | 0.33 |
| predicate_relax | 0.50 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.07 | 0.11 | 0.26 | 0.30 | 0.56 |
| ('GP', 'current') | 0.00 | 0.00 | 0.03 | 0.04 | 0.06 |
| ('GP', 'goal_recog') | 0.10 | 0.17 | 0.33 | 0.40 | 0.59 |
| ('GP', 'insight_generic') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.06 | 0.07 | 0.14 |
| ('GP', 'random') | 0.01 | 0.00 | 0.03 | 0.01 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 133.00 | 0.42 | 0.70 | 0.12 | 0.58 | 0.25 | 0.38 | 0.99 |
| current | 151.00 | 0.89 | 0.18 | 1.00 | 0.16 | 1.00 | 0.10 | 1.00 |
| goal_recog | 454.00 | 0.78 | 0.26 | 0.53 | 0.25 | 0.74 | 0.18 | 1.00 |
| insight_generic | 454.00 | 0.95 | 0.05 | 0.29 | 0.03 | 0.37 | 0.06 | 1.00 |
| insight_global | 454.00 | 0.93 | 0.05 | 0.29 | 0.07 | 0.37 | 0.10 | 1.00 |
| predicate_relax | 151.00 | 0.75 | 0.24 | 0.27 | 0.29 | 0.87 | 0.24 | 1.00 |
| random | 454.00 | 0.98 | 0.03 | 0.81 | 0.01 | 0.81 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.60 | 0.23 |
| current | 0.10 | 0.34 | 0.56 |
| goal_recog | 0.08 | 0.57 | 0.35 |
| insight_generic | 0.01 | 0.47 | 0.51 |
| insight_global | 0.02 | 0.81 | 0.17 |
| predicate_relax | 0.09 | 0.36 | 0.55 |
| random | 0.00 | 0.10 | 0.90 |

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
    GP   NaN       161    0.435      0.669

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

