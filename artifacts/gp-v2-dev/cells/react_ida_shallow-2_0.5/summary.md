# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory attention_belief 0.50 vs best reference insight_global 0.50 (gap +0.00, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.50 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.50 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.70 |
| goal_recog | 1.00 |
| insight_generic | 0.40 |
| insight_global | 0.50 |
| predicate_relax | 0.70 |
| random | 0.50 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 15.00 | 0.60 | 0.25 | 0.28 | 0.62 | 0.28 | 0.40 | 0.95 |
| current | 16.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 20.00 | 0.78 | 0.00 | 0.29 | 0.30 | 0.39 | 0.30 | 0.66 |
| insight_generic | 20.00 | 1.00 | 0.00 | 0.07 | 0.00 | 0.28 | 0.00 | 0.28 |
| insight_global | 20.00 | 0.64 | 0.00 | 0.07 | 0.40 | 0.28 | 0.70 | 0.28 |
| predicate_relax | 16.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.73 | 0.00 | 1.00 |
| random | 20.00 | 1.00 | 0.00 | 0.96 | 0.00 | 0.96 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.57 | 0.35 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.12 | 0.40 | 0.48 |
| insight_generic | 0.00 | 0.46 | 0.54 |
| insight_global | 0.14 | 0.58 | 0.28 |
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
    GP   NaN       161    0.012      0.509

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

