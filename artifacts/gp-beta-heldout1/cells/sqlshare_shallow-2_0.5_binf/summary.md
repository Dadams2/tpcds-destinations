# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=14 sessions; best trajectory goal_recog 0.41 vs best reference insight_generic 0.07 (gap +0.34, p=0.0977); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.07 |
| insight_global | 0.07 |
| predicate_relax | 0.07 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.07 |
| goal_recog | 0.73 |
| insight_generic | 0.07 |
| insight_global | 0.07 |
| predicate_relax | 0.13 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.50 |
| goal_recog | 0.71 |
| insight_generic | 0.31 |
| insight_global | 0.39 |
| predicate_relax | 0.51 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.27 | 0.33 | 0.27 | 0.60 |
| ('GP', 'current') | 0.00 | 0.07 | 0.00 | 0.00 | 0.07 |
| ('GP', 'goal_recog') | 0.27 | 0.33 | 0.47 | 0.53 | 0.73 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.00 | 0.07 | 0.00 | 0.00 | 0.20 |
| ('GP', 'random') | 0.00 | 0.07 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 39.00 | 0.35 | 0.70 | 0.28 | 0.70 | 0.33 | 0.41 | 0.98 |
| current | 39.00 | 0.97 | 0.00 | 1.00 | 0.05 | 1.00 | 0.03 | 1.00 |
| goal_recog | 114.00 | 0.20 | 0.93 | 0.26 | 0.88 | 0.44 | 0.49 | 0.97 |
| insight_generic | 114.00 | 0.92 | 0.00 | 0.19 | 0.17 | 0.69 | 0.09 | 1.00 |
| insight_global | 114.00 | 0.92 | 0.00 | 0.19 | 0.17 | 0.69 | 0.09 | 0.88 |
| predicate_relax | 39.00 | 0.53 | 0.80 | 0.50 | 0.40 | 1.00 | 0.23 | 1.00 |
| random | 114.00 | 0.96 | 0.04 | 0.94 | 0.04 | 0.94 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.43 | 0.45 |
| current | 0.03 | 0.00 | 0.97 |
| goal_recog | 0.13 | 0.33 | 0.54 |
| insight_generic | 0.02 | 0.47 | 0.51 |
| insight_global | 0.02 | 0.78 | 0.21 |
| predicate_relax | 0.11 | 0.18 | 0.71 |
| random | 0.00 | 0.02 | 0.97 |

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
    GP   NaN       294    0.051      0.708

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

