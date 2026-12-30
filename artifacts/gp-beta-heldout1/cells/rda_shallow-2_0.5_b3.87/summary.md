# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory attention_belief 0.17 vs best reference current 0.00 (gap +0.17, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.00 |
| goal_recog | 0.17 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.17 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.09 |
| goal_recog | 0.55 |
| insight_generic | 0.09 |
| insight_global | 0.18 |
| predicate_relax | 0.09 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.63 |
| goal_recog | 0.65 |
| insight_generic | 0.30 |
| insight_global | 0.32 |
| predicate_relax | 0.77 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 |
| ('GP', 'current') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 |
| ('GP', 'insight_generic') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'insight_global') | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 |
| ('GP', 'predicate_relax') | 0.09 | 0.09 | 0.18 | 0.18 | 0.09 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 15.00 | 0.78 | 0.25 | 0.18 | 0.12 | 0.41 | 0.07 | 0.56 |
| current | 15.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 17.00 | 0.93 | 0.00 | 0.63 | 0.12 | 0.94 | 0.06 | 0.99 |
| insight_generic | 17.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.38 | 0.00 | 1.00 |
| insight_global | 17.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.38 | 0.00 | 0.90 |
| predicate_relax | 15.00 | 0.70 | 0.50 | 0.79 | 0.38 | 1.00 | 0.20 | 1.00 |
| random | 17.00 | 1.00 | 0.00 | 0.76 | 0.00 | 0.76 | 0.00 | 0.90 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.59 | 0.40 |
| current | 0.00 | 0.07 | 0.93 |
| goal_recog | 0.04 | 0.47 | 0.49 |
| insight_generic | 0.00 | 0.49 | 0.51 |
| insight_global | 0.00 | 0.81 | 0.19 |
| predicate_relax | 0.10 | 0.23 | 0.67 |
| random | 0.00 | 0.09 | 0.91 |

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
    GP   NaN       294    0.037       0.21

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

