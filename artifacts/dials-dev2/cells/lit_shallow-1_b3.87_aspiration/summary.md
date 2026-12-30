# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=121 sessions; best trajectory attention_belief 0.36 vs best reference current 0.08 (gap +0.27, p=3.6e-15); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.07 |
| goal_recog | 0.15 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.14 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.09 |
| goal_recog | 0.27 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.20 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.33 |
| goal_recog | 0.39 |
| insight_generic | 0.27 |
| insight_global | 0.29 |
| predicate_relax | 0.39 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.42 | 0.47 | 0.43 | 0.44 | 0.52 |
| ('GP', 'current') | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 |
| ('GP', 'goal_recog') | 0.24 | 0.30 | 0.26 | 0.22 | 0.24 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.08 | 0.12 | 0.19 | 0.19 | 0.19 |
| ('GP', 'random') | 0.01 | 0.01 | 0.02 | 0.04 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1177.00 | 0.45 | 0.60 | 0.17 | 0.51 | 0.40 | 0.43 | 1.00 |
| current | 1257.00 | 0.91 | 0.11 | 1.00 | 0.10 | 1.00 | 0.10 | 1.00 |
| goal_recog | 1482.00 | 0.75 | 0.30 | 0.27 | 0.20 | 0.55 | 0.20 | 1.00 |
| insight_generic | 1482.00 | 0.97 | 0.01 | 0.28 | 0.04 | 0.60 | 0.04 | 1.00 |
| insight_global | 1482.00 | 0.96 | 0.02 | 0.28 | 0.04 | 0.60 | 0.06 | 1.00 |
| predicate_relax | 1257.00 | 0.79 | 0.17 | 0.26 | 0.20 | 0.49 | 0.18 | 1.00 |
| random | 1482.00 | 0.97 | 0.03 | 0.79 | 0.02 | 0.79 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.40 | 0.42 |
| current | 0.10 | 0.06 | 0.84 |
| goal_recog | 0.08 | 0.43 | 0.50 |
| insight_generic | 0.01 | 0.44 | 0.56 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.07 | 0.10 | 0.82 |
| random | 0.01 | 0.06 | 0.94 |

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
    GP   NaN       161    0.925      0.605

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

