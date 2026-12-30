# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory goal_recog 0.16 vs best reference insight_global 0.17 (gap -0.00, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.00 |
| insight_global | 0.17 |
| predicate_relax | 0.17 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.00 |
| goal_recog | 0.56 |
| insight_generic | 0.00 |
| insight_global | 0.22 |
| predicate_relax | 0.11 |
| random | 0.11 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.50 |
| goal_recog | 0.53 |
| insight_generic | 0.37 |
| insight_global | 0.48 |
| predicate_relax | 0.60 |
| random | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.22 | 0.33 | 0.33 | 0.33 | 0.78 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.22 | 0.33 | 0.33 | 0.33 | 0.56 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.11 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.11 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 17.00 | 0.39 | 1.00 | 0.19 | 0.62 | 0.41 | 0.29 | 0.74 |
| current | 18.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 42.00 | 0.73 | 0.20 | 0.35 | 0.29 | 0.82 | 0.14 | 0.98 |
| insight_generic | 42.00 | 1.00 | 0.00 | 0.26 | 0.00 | 0.75 | 0.00 | 1.00 |
| insight_global | 42.00 | 0.95 | 0.00 | 0.26 | 0.00 | 0.75 | 0.12 | 0.90 |
| predicate_relax | 18.00 | 0.81 | 0.25 | 0.79 | 0.11 | 1.00 | 0.06 | 1.00 |
| random | 42.00 | 1.00 | 0.00 | 0.76 | 0.00 | 0.76 | 0.00 | 0.95 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.62 | 0.28 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.03 | 0.51 | 0.46 |
| insight_generic | 0.00 | 0.56 | 0.44 |
| insight_global | 0.02 | 0.79 | 0.19 |
| predicate_relax | 0.03 | 0.09 | 0.88 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       294    0.031      0.221

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

