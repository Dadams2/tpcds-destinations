# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=65 sessions; best trajectory goal_recog 0.24 vs best reference insight_global 0.08 (gap +0.16, p=0.0013); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.02 |
| goal_recog | 0.37 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.20 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.04 |
| goal_recog | 0.53 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.41 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.43 |
| goal_recog | 0.57 |
| insight_generic | 0.25 |
| insight_global | 0.28 |
| predicate_relax | 0.49 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.03 | 0.13 | 0.24 | 0.26 | 0.60 |
| ('GP', 'current') | 0.00 | 0.00 | 0.06 | 0.01 | 0.03 |
| ('GP', 'goal_recog') | 0.07 | 0.20 | 0.36 | 0.36 | 0.53 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.00 | 0.04 | 0.20 | 0.19 | 0.43 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.01 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 158.00 | 0.27 | 0.88 | 0.14 | 0.72 | 0.38 | 0.46 | 1.00 |
| current | 158.00 | 0.96 | 0.00 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 419.00 | 0.48 | 0.62 | 0.46 | 0.48 | 0.68 | 0.31 | 0.99 |
| insight_generic | 419.00 | 0.92 | 0.11 | 0.28 | 0.08 | 0.51 | 0.06 | 1.00 |
| insight_global | 419.00 | 0.89 | 0.11 | 0.28 | 0.14 | 0.51 | 0.13 | 1.00 |
| predicate_relax | 158.00 | 0.45 | 0.55 | 0.25 | 0.54 | 0.49 | 0.34 | 1.00 |
| random | 419.00 | 0.99 | 0.01 | 0.88 | 0.01 | 0.88 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.30 | 0.49 |
| current | 0.06 | 0.00 | 0.94 |
| goal_recog | 0.14 | 0.39 | 0.47 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.03 | 0.77 | 0.20 |
| predicate_relax | 0.20 | 0.05 | 0.75 |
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
    GP   NaN       161    0.435      0.714

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

