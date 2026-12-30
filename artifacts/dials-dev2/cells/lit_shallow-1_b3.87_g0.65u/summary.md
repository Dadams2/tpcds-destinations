# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=20 sessions; best trajectory attention_belief 0.21 vs best reference insight_global 0.15 (gap +0.06, p=0.187); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.05 |
| current | 0.00 |
| goal_recog | 0.10 |
| insight_generic | 0.05 |
| insight_global | 0.15 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.00 |
| goal_recog | 0.08 |
| insight_generic | 0.04 |
| insight_global | 0.12 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.23 |
| goal_recog | 0.28 |
| insight_generic | 0.24 |
| insight_global | 0.28 |
| predicate_relax | 0.23 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.42 | 0.38 | 0.25 | 0.29 | 0.17 |
| ('GP', 'current') | 0.00 | 0.04 | 0.04 | 0.04 | 0.00 |
| ('GP', 'goal_recog') | 0.17 | 0.17 | 0.04 | 0.12 | 0.12 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.00 | 0.04 | 0.04 | 0.04 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 174.00 | 0.72 | 0.36 | 0.22 | 0.29 | 0.30 | 0.25 | 0.99 |
| current | 174.00 | 0.98 | 0.00 | 1.00 | 0.03 | 1.00 | 0.05 | 1.00 |
| goal_recog | 262.00 | 0.78 | 0.29 | 0.19 | 0.17 | 0.45 | 0.16 | 0.99 |
| insight_generic | 262.00 | 0.95 | 0.00 | 0.30 | 0.11 | 0.60 | 0.07 | 1.00 |
| insight_global | 262.00 | 0.92 | 0.00 | 0.30 | 0.15 | 0.60 | 0.12 | 1.00 |
| predicate_relax | 174.00 | 0.94 | 0.04 | 0.20 | 0.05 | 0.44 | 0.05 | 1.00 |
| random | 262.00 | 0.99 | 0.00 | 0.79 | 0.01 | 0.79 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.47 | 0.43 |
| current | 0.05 | 0.03 | 0.92 |
| goal_recog | 0.04 | 0.37 | 0.59 |
| insight_generic | 0.01 | 0.41 | 0.58 |
| insight_global | 0.02 | 0.79 | 0.19 |
| predicate_relax | 0.02 | 0.09 | 0.89 |
| random | 0.00 | 0.04 | 0.95 |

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
    GP   NaN       161    0.261      0.251

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

