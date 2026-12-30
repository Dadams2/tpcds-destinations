# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=74 sessions; best trajectory goal_recog 0.12 vs best reference insight_global 0.11 (gap +0.02, p=0.482); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.05 |
| insight_generic | 0.04 |
| insight_global | 0.11 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.08 |
| current | 0.00 |
| goal_recog | 0.05 |
| insight_generic | 0.04 |
| insight_global | 0.11 |
| predicate_relax | 0.04 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.26 |
| goal_recog | 0.34 |
| insight_generic | 0.22 |
| insight_global | 0.31 |
| predicate_relax | 0.26 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.12 | 0.05 | 0.01 | 0.00 | 0.05 |
| ('GP', 'current') | 0.03 | 0.01 | 0.01 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.19 | 0.14 | 0.12 | 0.07 | 0.07 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.04 | 0.01 | 0.01 | 0.00 | 0.01 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 680.00 | 0.91 | 0.11 | 0.16 | 0.11 | 0.34 | 0.06 | 0.98 |
| current | 696.00 | 0.98 | 0.03 | 1.00 | 0.01 | 1.00 | 0.01 | 1.00 |
| goal_recog | 2083.00 | 0.94 | 0.04 | 0.17 | 0.06 | 0.41 | 0.08 | 1.00 |
| insight_generic | 2083.00 | 0.95 | 0.05 | 0.18 | 0.03 | 0.36 | 0.06 | 1.00 |
| insight_global | 2083.00 | 0.84 | 0.19 | 0.18 | 0.20 | 0.36 | 0.14 | 1.00 |
| predicate_relax | 696.00 | 0.98 | 0.02 | 0.23 | 0.02 | 0.49 | 0.02 | 1.00 |
| random | 2083.00 | 0.99 | 0.01 | 0.93 | 0.00 | 0.93 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.02 | 0.50 | 0.48 |
| current | 0.01 | 0.01 | 0.98 |
| goal_recog | 0.02 | 0.40 | 0.58 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.03 | 0.92 | 0.05 |
| predicate_relax | 0.01 | 0.14 | 0.85 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       290    0.255      0.178

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

