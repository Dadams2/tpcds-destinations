# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=34 sessions; best trajectory goal_recog 0.25 vs best reference insight_global 0.09 (gap +0.16, p=0.0511); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.18 |
| current | 0.00 |
| goal_recog | 0.26 |
| insight_generic | 0.03 |
| insight_global | 0.09 |
| predicate_relax | 0.06 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.07 |
| goal_recog | 0.43 |
| insight_generic | 0.02 |
| insight_global | 0.07 |
| predicate_relax | 0.09 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.36 |
| goal_recog | 0.47 |
| insight_generic | 0.24 |
| insight_global | 0.26 |
| predicate_relax | 0.37 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.30 | 0.35 | 0.30 | 0.41 | 0.41 |
| ('GP', 'current') | 0.04 | 0.04 | 0.04 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.30 | 0.37 | 0.35 | 0.41 | 0.43 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.04 | 0.04 | 0.04 | 0.11 | 0.11 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 134.00 | 0.64 | 0.44 | 0.14 | 0.30 | 0.25 | 0.21 | 0.99 |
| current | 135.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 262.00 | 0.85 | 0.18 | 0.18 | 0.12 | 0.57 | 0.14 | 1.00 |
| insight_generic | 262.00 | 0.98 | 0.00 | 0.30 | 0.00 | 0.52 | 0.04 | 1.00 |
| insight_global | 262.00 | 0.93 | 0.09 | 0.30 | 0.05 | 0.52 | 0.09 | 1.00 |
| predicate_relax | 135.00 | 0.97 | 0.03 | 0.19 | 0.03 | 0.46 | 0.03 | 1.00 |
| random | 262.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.39 | 0.52 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.06 | 0.37 | 0.56 |
| insight_generic | 0.01 | 0.38 | 0.61 |
| insight_global | 0.02 | 0.72 | 0.26 |
| predicate_relax | 0.01 | 0.09 | 0.90 |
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
    GP   NaN       161    0.286      0.401

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

