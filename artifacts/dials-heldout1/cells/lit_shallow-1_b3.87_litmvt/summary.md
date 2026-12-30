# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=50 sessions; best trajectory attention_belief 0.39 vs best reference insight_global 0.08 (gap +0.31, p=0.000952); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.06 |
| goal_recog | 0.30 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.16 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.89 |
| current | 0.09 |
| goal_recog | 0.56 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.23 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.39 |
| goal_recog | 0.41 |
| insight_generic | 0.32 |
| insight_global | 0.37 |
| predicate_relax | 0.42 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.47 | 0.47 | 0.77 | 0.79 | 0.89 |
| ('GP', 'current') | 0.04 | 0.04 | 0.08 | 0.08 | 0.09 |
| ('GP', 'goal_recog') | 0.32 | 0.32 | 0.53 | 0.53 | 0.56 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.09 | 0.09 | 0.18 | 0.18 | 0.23 |
| ('GP', 'random') | 0.01 | 0.03 | 0.04 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 83.00 | 0.60 | 0.29 | 0.26 | 0.50 | 0.60 | 0.45 | 0.98 |
| current | 83.00 | 0.98 | 0.00 | 1.00 | 0.00 | 1.00 | 0.06 | 1.00 |
| goal_recog | 99.00 | 0.71 | 0.36 | 0.62 | 0.26 | 0.72 | 0.25 | 1.00 |
| insight_generic | 99.00 | 0.97 | 0.04 | 0.40 | 0.04 | 0.68 | 0.03 | 1.00 |
| insight_global | 99.00 | 0.94 | 0.04 | 0.40 | 0.10 | 0.68 | 0.06 | 1.00 |
| predicate_relax | 83.00 | 0.71 | 0.38 | 0.26 | 0.26 | 1.00 | 0.14 | 1.00 |
| random | 99.00 | 0.98 | 0.04 | 0.82 | 0.02 | 0.82 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.25 | 0.37 | 0.38 |
| current | 0.06 | 0.00 | 0.94 |
| goal_recog | 0.13 | 0.30 | 0.56 |
| insight_generic | 0.01 | 0.29 | 0.70 |
| insight_global | 0.01 | 0.63 | 0.36 |
| predicate_relax | 0.12 | 0.08 | 0.80 |
| random | 0.00 | 0.05 | 0.94 |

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
    GP   NaN       321    0.364      0.489

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

