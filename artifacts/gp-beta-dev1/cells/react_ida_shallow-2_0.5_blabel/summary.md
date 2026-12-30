# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.33 vs best reference insight_global 0.67 (gap -0.33, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.33 |
| insight_global | 0.67 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.00 |
| goal_recog | 0.67 |
| insight_generic | 0.33 |
| insight_global | 0.67 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.27 |
| goal_recog | 0.50 |
| insight_generic | 0.47 |
| insight_global | 0.73 |
| predicate_relax | 0.27 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.33 | 0.33 | 0.33 | 0.67 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.33 | 0.33 | 0.33 | 0.33 | 0.67 |
| ('GP', 'insight_generic') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'insight_global') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 7.00 | 0.02 | 1.00 | 0.19 | 1.00 | 0.19 | 0.86 | 0.52 |
| current | 7.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 19.00 | 0.75 | 0.00 | 0.40 | 0.40 | 0.55 | 0.32 | 0.90 |
| insight_generic | 19.00 | 0.71 | 0.00 | 0.10 | 0.40 | 0.14 | 0.42 | 0.91 |
| insight_global | 19.00 | 0.66 | 0.00 | 0.10 | 0.40 | 0.14 | 0.68 | 0.91 |
| predicate_relax | 7.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 19.00 | 1.00 | 0.00 | 0.97 | 0.00 | 0.97 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.34 | 0.49 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.13 | 0.00 | 0.87 |
| insight_generic | 0.08 | 0.58 | 0.34 |
| insight_global | 0.24 | 0.76 | 0.00 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       161    0.019      0.436

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

