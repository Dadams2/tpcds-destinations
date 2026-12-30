# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=116 sessions; best trajectory attention_belief 0.36 vs best reference current 0.08 (gap +0.28, p=1.63e-14); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.05 |
| goal_recog | 0.12 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.11 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.10 |
| goal_recog | 0.22 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.24 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.34 |
| goal_recog | 0.34 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.40 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.47 | 0.43 | 0.43 | 0.41 | 0.56 |
| ('GP', 'current') | 0.08 | 0.09 | 0.12 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.29 | 0.26 | 0.25 | 0.22 | 0.20 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.16 | 0.14 | 0.21 |
| ('GP', 'random') | 0.02 | 0.00 | 0.06 | 0.02 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1172.00 | 0.46 | 0.65 | 0.17 | 0.49 | 0.33 | 0.42 | 1.00 |
| current | 1247.00 | 0.91 | 0.12 | 1.00 | 0.08 | 1.00 | 0.09 | 1.00 |
| goal_recog | 1504.00 | 0.80 | 0.24 | 0.21 | 0.16 | 0.52 | 0.19 | 1.00 |
| insight_generic | 1504.00 | 0.98 | 0.01 | 0.29 | 0.02 | 0.59 | 0.03 | 1.00 |
| insight_global | 1504.00 | 0.96 | 0.06 | 0.29 | 0.04 | 0.59 | 0.05 | 1.00 |
| predicate_relax | 1247.00 | 0.80 | 0.17 | 0.24 | 0.17 | 0.49 | 0.16 | 1.00 |
| random | 1504.00 | 0.97 | 0.02 | 0.81 | 0.02 | 0.81 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.40 | 0.40 |
| current | 0.09 | 0.08 | 0.82 |
| goal_recog | 0.09 | 0.42 | 0.48 |
| insight_generic | 0.01 | 0.44 | 0.56 |
| insight_global | 0.01 | 0.80 | 0.19 |
| predicate_relax | 0.06 | 0.12 | 0.81 |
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
    GP   NaN       161    0.857      0.566

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

