# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory attention_belief 0.50 vs best reference current 0.00 (gap +0.50, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.00 |
| goal_recog | 0.60 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.20 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.00 |
| goal_recog | 0.60 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.20 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.66 |
| goal_recog | 0.94 |
| insight_generic | 0.14 |
| insight_global | 0.14 |
| predicate_relax | 0.76 |
| random | 0.50 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.40 | 0.60 | 0.60 | 0.60 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.40 | 0.40 | 0.60 | 0.60 | 0.60 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.20 | 0.20 | 0.20 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 17.00 | 0.04 | 1.00 | 0.07 | 1.00 | 0.08 | 0.77 | 0.94 |
| current | 17.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 19.00 | 0.06 | 1.00 | 0.34 | 1.00 | 0.34 | 0.68 | 0.95 |
| insight_generic | 19.00 | 1.00 | 0.00 | 0.64 | 0.00 | 0.71 | 0.00 | 1.00 |
| insight_global | 19.00 | 1.00 | 0.00 | 0.64 | 0.00 | 0.71 | 0.00 | 0.89 |
| predicate_relax | 17.00 | 0.97 | 0.00 | 0.01 | 0.00 | 0.02 | 0.06 | 1.00 |
| random | 19.00 | 1.00 | 0.00 | 0.66 | 0.00 | 0.66 | 0.00 | 0.82 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.28 | 0.53 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.26 | 0.08 | 0.65 |
| insight_generic | 0.00 | 0.33 | 0.67 |
| insight_global | 0.00 | 0.74 | 0.26 |
| predicate_relax | 0.07 | 0.00 | 0.93 |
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
    GP   NaN       294    0.017      0.212

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

