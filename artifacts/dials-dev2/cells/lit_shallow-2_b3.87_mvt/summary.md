# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=65 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.08 (gap +0.21, p=0.000528); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.18 |
| current | 0.00 |
| goal_recog | 0.34 |
| insight_generic | 0.02 |
| insight_global | 0.08 |
| predicate_relax | 0.05 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.06 |
| goal_recog | 0.61 |
| insight_generic | 0.01 |
| insight_global | 0.06 |
| predicate_relax | 0.16 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.41 |
| goal_recog | 0.56 |
| insight_generic | 0.21 |
| insight_global | 0.26 |
| predicate_relax | 0.42 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.30 | 0.32 | 0.43 | 0.59 |
| ('GP', 'current') | 0.05 | 0.04 | 0.04 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.25 | 0.32 | 0.41 | 0.51 | 0.59 |
| ('GP', 'insight_generic') | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.05 | 0.05 | 0.08 | 0.13 | 0.17 |
| ('GP', 'random') | 0.01 | 0.00 | 0.01 | 0.01 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 194.00 | 0.46 | 0.56 | 0.25 | 0.54 | 0.38 | 0.38 | 0.99 |
| current | 194.00 | 0.98 | 0.04 | 1.00 | 0.04 | 1.00 | 0.02 | 1.00 |
| goal_recog | 391.00 | 0.51 | 0.55 | 0.52 | 0.40 | 0.71 | 0.28 | 1.00 |
| insight_generic | 391.00 | 0.98 | 0.00 | 0.29 | 0.02 | 0.60 | 0.03 | 1.00 |
| insight_global | 391.00 | 0.93 | 0.00 | 0.29 | 0.10 | 0.60 | 0.09 | 1.00 |
| predicate_relax | 194.00 | 0.82 | 0.21 | 0.34 | 0.17 | 0.56 | 0.11 | 1.00 |
| random | 391.00 | 1.00 | 0.00 | 0.87 | 0.00 | 0.87 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.35 | 0.49 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.12 | 0.40 | 0.47 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.06 | 0.08 | 0.87 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       161    0.491      0.649

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

