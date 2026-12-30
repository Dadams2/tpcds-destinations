# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=118 sessions; best trajectory goal_recog 0.37 vs best reference insight_global 0.08 (gap +0.30, p=2.27e-10); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.03 |
| goal_recog | 0.44 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.06 |
| goal_recog | 0.59 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.31 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.40 |
| goal_recog | 0.62 |
| insight_generic | 0.27 |
| insight_global | 0.29 |
| predicate_relax | 0.45 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.26 | 0.26 | 0.41 | 0.52 |
| ('GP', 'current') | 0.02 | 0.03 | 0.03 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.26 | 0.32 | 0.44 | 0.53 | 0.57 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.02 | 0.10 | 0.10 | 0.26 | 0.27 |
| ('GP', 'random') | 0.01 | 0.01 | 0.01 | 0.03 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 577.00 | 0.26 | 0.83 | 0.06 | 0.79 | 0.27 | 0.50 | 1.00 |
| current | 584.00 | 0.96 | 0.03 | 1.00 | 0.04 | 1.00 | 0.06 | 1.00 |
| goal_recog | 1106.00 | 0.42 | 0.65 | 0.09 | 0.52 | 0.33 | 0.41 | 1.00 |
| insight_generic | 1106.00 | 0.96 | 0.04 | 0.20 | 0.07 | 0.49 | 0.05 | 1.00 |
| insight_global | 1106.00 | 0.93 | 0.04 | 0.20 | 0.12 | 0.49 | 0.10 | 1.00 |
| predicate_relax | 584.00 | 0.52 | 0.47 | 0.21 | 0.47 | 0.61 | 0.30 | 1.00 |
| random | 1106.00 | 0.98 | 0.02 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.31 | 0.48 |
| current | 0.06 | 0.04 | 0.90 |
| goal_recog | 0.20 | 0.39 | 0.41 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.03 | 0.83 | 0.14 |
| predicate_relax | 0.19 | 0.10 | 0.71 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       161    0.826       0.73

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

