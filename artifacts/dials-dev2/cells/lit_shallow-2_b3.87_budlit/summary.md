# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=39 sessions; best trajectory goal_recog 0.28 vs best reference insight_global 0.08 (gap +0.21, p=0.0128); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.00 |
| insight_global | 0.08 |
| predicate_relax | 0.08 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.08 |
| goal_recog | 0.58 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.17 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.42 |
| goal_recog | 0.53 |
| insight_generic | 0.19 |
| insight_global | 0.23 |
| predicate_relax | 0.42 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.32 | 0.38 | 0.41 | 0.53 | 0.62 |
| ('GP', 'current') | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.32 | 0.38 | 0.47 | 0.53 | 0.58 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.06 | 0.06 | 0.06 | 0.13 | 0.17 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 69.00 | 0.32 | 0.82 | 0.17 | 0.62 | 0.35 | 0.45 | 0.96 |
| current | 69.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.01 | 1.00 |
| goal_recog | 138.00 | 0.56 | 0.53 | 0.59 | 0.48 | 0.76 | 0.26 | 1.00 |
| insight_generic | 138.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.34 | 0.00 | 1.00 |
| insight_global | 138.00 | 0.89 | 0.00 | 0.17 | 0.19 | 0.34 | 0.12 | 1.00 |
| predicate_relax | 69.00 | 0.85 | 0.12 | 0.41 | 0.15 | 0.81 | 0.07 | 1.00 |
| random | 138.00 | 1.00 | 0.00 | 0.87 | 0.00 | 0.87 | 0.00 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.35 | 0.46 |
| current | 0.01 | 0.00 | 0.99 |
| goal_recog | 0.12 | 0.35 | 0.53 |
| insight_generic | 0.00 | 0.50 | 0.50 |
| insight_global | 0.02 | 0.83 | 0.15 |
| predicate_relax | 0.03 | 0.06 | 0.91 |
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
    GP   NaN       161    0.329      0.677

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

