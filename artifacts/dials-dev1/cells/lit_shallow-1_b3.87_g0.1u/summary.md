# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=43 sessions; best trajectory attention_belief 0.37 vs best reference current 0.08 (gap +0.29, p=1.79e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.05 |
| goal_recog | 0.09 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.08 |
| goal_recog | 0.18 |
| insight_generic | 0.04 |
| insight_global | 0.06 |
| predicate_relax | 0.16 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.29 |
| goal_recog | 0.24 |
| insight_generic | 0.29 |
| insight_global | 0.30 |
| predicate_relax | 0.32 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.57 | 0.55 | 0.45 | 0.41 | 0.45 |
| ('GP', 'current') | 0.12 | 0.08 | 0.06 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.29 | 0.33 | 0.28 | 0.23 | 0.20 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.10 | 0.04 | 0.08 | 0.10 | 0.16 |
| ('GP', 'random') | 0.00 | 0.00 | 0.04 | 0.02 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 303.00 | 0.49 | 0.59 | 0.18 | 0.48 | 0.31 | 0.41 | 1.00 |
| current | 304.00 | 0.94 | 0.00 | 1.00 | 0.08 | 1.00 | 0.09 | 1.00 |
| goal_recog | 391.00 | 0.82 | 0.20 | 0.51 | 0.16 | 0.70 | 0.20 | 1.00 |
| insight_generic | 391.00 | 0.95 | 0.05 | 0.30 | 0.03 | 0.52 | 0.05 | 1.00 |
| insight_global | 391.00 | 0.94 | 0.05 | 0.30 | 0.04 | 0.52 | 0.06 | 1.00 |
| predicate_relax | 304.00 | 0.88 | 0.13 | 0.20 | 0.09 | 0.45 | 0.10 | 1.00 |
| random | 391.00 | 1.00 | 0.00 | 0.79 | 0.00 | 0.79 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.44 | 0.39 |
| current | 0.09 | 0.02 | 0.89 |
| goal_recog | 0.09 | 0.42 | 0.49 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.01 | 0.75 | 0.23 |
| predicate_relax | 0.04 | 0.16 | 0.80 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       161    0.398       0.37

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

