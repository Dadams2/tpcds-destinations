# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=56 sessions; best trajectory goal_recog 0.28 vs best reference insight_global 0.09 (gap +0.19, p=0.00288); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.00 |
| goal_recog | 0.34 |
| insight_generic | 0.02 |
| insight_global | 0.09 |
| predicate_relax | 0.05 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.07 |
| goal_recog | 0.60 |
| insight_generic | 0.01 |
| insight_global | 0.07 |
| predicate_relax | 0.19 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.38 |
| goal_recog | 0.56 |
| insight_generic | 0.22 |
| insight_global | 0.27 |
| predicate_relax | 0.39 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.27 | 0.31 | 0.36 | 0.49 | 0.61 |
| ('GP', 'current') | 0.06 | 0.04 | 0.04 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.27 | 0.33 | 0.41 | 0.53 | 0.59 |
| ('GP', 'insight_generic') | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.06 | 0.04 | 0.07 | 0.14 | 0.19 |
| ('GP', 'random') | 0.01 | 0.00 | 0.01 | 0.01 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 142.00 | 0.38 | 0.67 | 0.18 | 0.56 | 0.36 | 0.42 | 0.99 |
| current | 142.00 | 0.98 | 0.00 | 1.00 | 0.03 | 1.00 | 0.03 | 1.00 |
| goal_recog | 295.00 | 0.55 | 0.47 | 0.59 | 0.43 | 0.77 | 0.27 | 1.00 |
| insight_generic | 295.00 | 0.98 | 0.00 | 0.28 | 0.00 | 0.59 | 0.04 | 1.00 |
| insight_global | 295.00 | 0.91 | 0.08 | 0.28 | 0.11 | 0.59 | 0.12 | 1.00 |
| predicate_relax | 142.00 | 0.82 | 0.22 | 0.36 | 0.15 | 0.59 | 0.11 | 1.00 |
| random | 295.00 | 1.00 | 0.00 | 0.86 | 0.00 | 0.86 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.33 | 0.47 |
| current | 0.03 | 0.00 | 0.97 |
| goal_recog | 0.13 | 0.36 | 0.51 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.02 | 0.80 | 0.17 |
| predicate_relax | 0.06 | 0.06 | 0.88 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       161    0.435      0.657

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

