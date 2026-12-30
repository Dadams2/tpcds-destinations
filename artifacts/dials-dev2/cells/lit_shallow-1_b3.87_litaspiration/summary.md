# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=101 sessions; best trajectory attention_belief 0.35 vs best reference insight_global 0.09 (gap +0.26, p=8.31e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.08 |
| goal_recog | 0.17 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.15 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.08 |
| goal_recog | 0.28 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.22 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.33 |
| goal_recog | 0.41 |
| insight_generic | 0.29 |
| insight_global | 0.30 |
| predicate_relax | 0.41 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.43 | 0.49 | 0.43 | 0.46 | 0.56 |
| ('GP', 'current') | 0.05 | 0.06 | 0.06 | 0.06 | 0.08 |
| ('GP', 'goal_recog') | 0.25 | 0.31 | 0.28 | 0.25 | 0.28 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.06 | 0.10 | 0.18 | 0.17 | 0.19 |
| ('GP', 'random') | 0.01 | 0.00 | 0.03 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 810.00 | 0.47 | 0.59 | 0.17 | 0.47 | 0.40 | 0.41 | 1.00 |
| current | 861.00 | 0.94 | 0.06 | 1.00 | 0.05 | 1.00 | 0.05 | 1.00 |
| goal_recog | 991.00 | 0.76 | 0.29 | 0.23 | 0.21 | 0.38 | 0.20 | 1.00 |
| insight_generic | 991.00 | 0.96 | 0.02 | 0.33 | 0.05 | 0.60 | 0.05 | 1.00 |
| insight_global | 991.00 | 0.96 | 0.03 | 0.33 | 0.07 | 0.60 | 0.06 | 1.00 |
| predicate_relax | 861.00 | 0.84 | 0.11 | 0.24 | 0.15 | 0.40 | 0.14 | 1.00 |
| random | 991.00 | 0.98 | 0.01 | 0.85 | 0.01 | 0.85 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.40 | 0.42 |
| current | 0.05 | 0.06 | 0.89 |
| goal_recog | 0.08 | 0.42 | 0.50 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.01 | 0.83 | 0.15 |
| predicate_relax | 0.07 | 0.11 | 0.82 |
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
    GP   NaN       161    0.801      0.595

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

