# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=81 sessions; best trajectory goal_recog 0.41 vs best reference insight_global 0.05 (gap +0.36, p=2.52e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.07 |
| goal_recog | 0.49 |
| insight_generic | 0.04 |
| insight_global | 0.05 |
| predicate_relax | 0.17 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.06 |
| goal_recog | 0.58 |
| insight_generic | 0.03 |
| insight_global | 0.04 |
| predicate_relax | 0.26 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.40 |
| goal_recog | 0.65 |
| insight_generic | 0.22 |
| insight_global | 0.24 |
| predicate_relax | 0.50 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.22 | 0.24 | 0.35 | 0.37 | 0.54 |
| ('GP', 'current') | 0.03 | 0.04 | 0.03 | 0.05 | 0.06 |
| ('GP', 'goal_recog') | 0.33 | 0.36 | 0.48 | 0.49 | 0.59 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.03 | 0.05 | 0.16 | 0.18 | 0.26 |
| ('GP', 'random') | 0.00 | 0.02 | 0.03 | 0.01 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 253.00 | 0.49 | 0.49 | 0.07 | 0.61 | 0.34 | 0.44 | 0.97 |
| current | 268.00 | 0.96 | 0.01 | 1.00 | 0.04 | 1.00 | 0.07 | 1.00 |
| goal_recog | 502.00 | 0.45 | 0.60 | 0.26 | 0.50 | 0.51 | 0.39 | 1.00 |
| insight_generic | 502.00 | 0.96 | 0.05 | 0.18 | 0.02 | 0.39 | 0.04 | 1.00 |
| insight_global | 502.00 | 0.96 | 0.05 | 0.18 | 0.02 | 0.39 | 0.05 | 1.00 |
| predicate_relax | 268.00 | 0.62 | 0.31 | 0.23 | 0.38 | 0.48 | 0.29 | 1.00 |
| random | 502.00 | 0.99 | 0.01 | 0.80 | 0.01 | 0.80 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.46 | 0.36 |
| current | 0.07 | 0.25 | 0.68 |
| goal_recog | 0.17 | 0.50 | 0.33 |
| insight_generic | 0.01 | 0.52 | 0.47 |
| insight_global | 0.01 | 0.83 | 0.16 |
| predicate_relax | 0.13 | 0.28 | 0.59 |
| random | 0.00 | 0.13 | 0.87 |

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
    GP   NaN       161     0.59      0.711

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

