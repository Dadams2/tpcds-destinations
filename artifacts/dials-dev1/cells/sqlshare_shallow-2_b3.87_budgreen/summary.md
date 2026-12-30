# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory attention_belief 0.52 vs best reference insight_generic 0.17 (gap +0.36, p=0.312); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.17 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.17 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.27 |
| goal_recog | 0.52 |
| insight_generic | 0.33 |
| insight_global | 0.37 |
| predicate_relax | 0.27 |
| random | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.67 | 0.33 | 0.83 | 0.67 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 0.17 | 0.50 | 0.33 |
| ('GP', 'insight_generic') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'insight_global') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 12.00 | 0.58 | 0.33 | 0.14 | 0.50 | 0.29 | 0.50 | 0.35 |
| current | 12.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 15.00 | 0.47 | 0.50 | 0.15 | 0.50 | 0.30 | 0.33 | 0.82 |
| insight_generic | 15.00 | 0.92 | 0.00 | 0.27 | 0.12 | 0.71 | 0.07 | 0.92 |
| insight_global | 15.00 | 0.92 | 0.00 | 0.27 | 0.12 | 0.71 | 0.07 | 0.92 |
| predicate_relax | 12.00 | 1.00 | 0.00 | 0.22 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 15.00 | 1.00 | 0.00 | 0.96 | 0.00 | 0.96 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.47 | 0.38 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.16 | 0.41 | 0.43 |
| insight_generic | 0.01 | 0.45 | 0.53 |
| insight_global | 0.01 | 0.61 | 0.37 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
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
    GP   NaN       161    0.037      0.571

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

