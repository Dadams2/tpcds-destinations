# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=52 sessions; best trajectory goal_recog 0.83 vs best reference current 0.25 (gap +0.58, p=5.47e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.23 |
| goal_recog | 0.79 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.33 |
| random | 0.06 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.17 |
| goal_recog | 0.85 |
| insight_generic | 0.03 |
| insight_global | 0.10 |
| predicate_relax | 0.28 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.53 |
| goal_recog | 0.63 |
| insight_generic | 0.22 |
| insight_global | 0.27 |
| predicate_relax | 0.59 |
| random | 0.41 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.90 | 0.86 | 0.82 | 0.83 | 0.82 |
| ('GP', 'current') | 0.18 | 0.18 | 0.17 | 0.18 | 0.17 |
| ('GP', 'goal_recog') | 0.89 | 0.89 | 0.86 | 0.85 | 0.85 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.24 | 0.25 | 0.26 | 0.28 | 0.29 |
| ('GP', 'random') | 0.01 | 0.04 | 0.04 | 0.08 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 161.00 | 0.25 | 0.78 | 0.32 | 0.71 | 0.51 | 0.54 | 1.00 |
| current | 197.00 | 0.72 | 0.39 | 1.00 | 0.28 | 1.00 | 0.18 | 1.00 |
| goal_recog | 197.00 | 0.30 | 0.78 | 0.15 | 0.61 | 0.41 | 0.66 | 1.00 |
| insight_generic | 197.00 | 1.00 | 0.00 | 0.29 | 0.00 | 0.38 | 0.00 | 0.92 |
| insight_global | 197.00 | 0.99 | 0.00 | 0.29 | 0.00 | 0.38 | 0.02 | 0.92 |
| predicate_relax | 197.00 | 0.62 | 0.39 | 0.88 | 0.43 | 0.88 | 0.41 | 1.00 |
| random | 197.00 | 0.94 | 0.10 | 0.70 | 0.06 | 0.70 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.30 | 0.56 | 0.14 |
| current | 0.18 | 0.39 | 0.43 |
| goal_recog | 0.29 | 0.57 | 0.14 |
| insight_generic | 0.00 | 0.43 | 0.56 |
| insight_global | 0.01 | 0.81 | 0.18 |
| predicate_relax | 0.15 | 0.34 | 0.51 |
| random | 0.01 | 0.34 | 0.65 |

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
    GP   NaN       161    0.665      0.603

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

