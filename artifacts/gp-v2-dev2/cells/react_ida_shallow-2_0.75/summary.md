# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory predicate_relax 0.03 vs best reference insight_global 0.33 (gap -0.31, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.33 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.25 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.25 |
| predicate_relax | 0.25 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.23 |
| goal_recog | 0.40 |
| insight_generic | 0.33 |
| insight_global | 0.50 |
| predicate_relax | 0.27 |
| random | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.25 | 0.25 | 0.25 | 0.50 |
| ('GP', 'current') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'goal_recog') | 0.25 | 0.25 | 0.25 | 0.25 | 0.50 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'predicate_relax') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 23.00 | 1.00 | 0.00 | 0.29 | 0.00 | 0.48 | 0.00 | 0.70 |
| current | 23.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 35.00 | 1.00 | 0.00 | 0.16 | 0.00 | 0.42 | 0.00 | 0.84 |
| insight_generic | 35.00 | 1.00 | 0.00 | 0.50 | 0.00 | 0.50 | 0.00 | 0.88 |
| insight_global | 35.00 | 0.99 | 0.00 | 0.50 | 0.00 | 0.50 | 0.14 | 0.88 |
| predicate_relax | 23.00 | 0.91 | 0.00 | 0.51 | 0.17 | 0.63 | 0.09 | 1.00 |
| random | 35.00 | 1.00 | 0.00 | 0.96 | 0.00 | 0.96 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.00 | 0.19 | 0.81 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.00 | 0.27 | 0.73 |
| insight_generic | 0.00 | 0.60 | 0.40 |
| insight_global | 0.09 | 0.63 | 0.29 |
| predicate_relax | 0.02 | 0.02 | 0.96 |
| random | 0.00 | 0.00 | 1.00 |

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
    GP   NaN       229    0.017      0.462

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

