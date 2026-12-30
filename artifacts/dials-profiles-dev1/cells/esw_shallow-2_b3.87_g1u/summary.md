# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=10 sessions; best trajectory goal_recog 0.06 vs best reference insight_generic 0.20 (gap -0.14, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.10 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.10 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.26 |
| goal_recog | 0.43 |
| insight_generic | 0.28 |
| insight_global | 0.33 |
| predicate_relax | 0.26 |
| random | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.10 | 0.10 | 0.00 | 0.00 | 0.10 |
| ('GP', 'insight_generic') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| ('GP', 'insight_global') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 121.00 | 0.92 | 0.13 | 0.30 | 0.07 | 0.36 | 0.03 | 0.95 |
| current | 134.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 317.00 | 0.93 | 0.00 | 0.19 | 0.11 | 0.35 | 0.09 | 1.00 |
| insight_generic | 317.00 | 0.88 | 0.00 | 0.36 | 0.00 | 0.58 | 0.25 | 1.00 |
| insight_global | 317.00 | 0.88 | 0.00 | 0.36 | 0.00 | 0.58 | 0.25 | 1.00 |
| predicate_relax | 134.00 | 1.00 | 0.00 | 0.32 | 0.00 | 0.54 | 0.00 | 1.00 |
| random | 317.00 | 1.00 | 0.00 | 0.92 | 0.00 | 0.92 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.56 | 0.44 |
| current | 0.00 | 0.02 | 0.98 |
| goal_recog | 0.02 | 0.42 | 0.56 |
| insight_generic | 0.05 | 0.37 | 0.58 |
| insight_global | 0.05 | 0.71 | 0.24 |
| predicate_relax | 0.00 | 0.18 | 0.81 |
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
    GP   NaN       313    0.032       0.14

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

