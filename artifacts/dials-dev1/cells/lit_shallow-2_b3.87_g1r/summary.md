# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=23 sessions; best trajectory goal_recog 0.08 vs best reference insight_global 0.09 (gap -0.00, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.04 |
| current | 0.04 |
| goal_recog | 0.04 |
| insight_generic | 0.04 |
| insight_global | 0.09 |
| predicate_relax | 0.04 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.04 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.28 |
| goal_recog | 0.30 |
| insight_generic | 0.29 |
| insight_global | 0.31 |
| predicate_relax | 0.31 |
| random | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.04 | 0.04 | 0.00 | 0.00 | 0.04 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.04 |
| ('GP', 'goal_recog') | 0.08 | 0.12 | 0.08 | 0.00 | 0.00 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.04 |
| ('GP', 'random') | 0.04 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 123.00 | 0.89 | 0.16 | 0.19 | 0.08 | 0.34 | 0.04 | 0.95 |
| current | 124.00 | 0.98 | 0.00 | 1.00 | 0.05 | 1.00 | 0.02 | 1.00 |
| goal_recog | 283.00 | 0.98 | 0.00 | 0.23 | 0.02 | 0.51 | 0.04 | 1.00 |
| insight_generic | 283.00 | 0.93 | 0.15 | 0.17 | 0.08 | 0.38 | 0.04 | 1.00 |
| insight_global | 283.00 | 0.92 | 0.15 | 0.17 | 0.08 | 0.38 | 0.05 | 1.00 |
| predicate_relax | 124.00 | 0.97 | 0.03 | 0.14 | 0.05 | 0.41 | 0.04 | 1.00 |
| random | 283.00 | 0.99 | 0.01 | 0.88 | 0.01 | 0.88 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.02 | 0.62 | 0.36 |
| current | 0.02 | 0.01 | 0.97 |
| goal_recog | 0.01 | 0.52 | 0.47 |
| insight_generic | 0.01 | 0.47 | 0.52 |
| insight_global | 0.01 | 0.89 | 0.10 |
| predicate_relax | 0.01 | 0.21 | 0.78 |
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
    GP   NaN       161    0.155      0.201

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

