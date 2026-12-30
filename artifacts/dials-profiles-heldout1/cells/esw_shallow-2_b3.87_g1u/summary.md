# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.03 vs best reference insight_generic 0.18 (gap -0.15, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.18 |
| insight_global | 0.18 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.18 |
| insight_global | 0.18 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.28 |
| goal_recog | 0.27 |
| insight_generic | 0.35 |
| insight_global | 0.37 |
| predicate_relax | 0.25 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.09 | 0.09 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_generic') | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 |
| ('GP', 'insight_global') | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 203.00 | 0.98 | 0.02 | 0.14 | 0.03 | 0.32 | 0.02 | 1.00 |
| current | 209.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 544.00 | 0.98 | 0.00 | 0.13 | 0.02 | 0.25 | 0.03 | 0.99 |
| insight_generic | 544.00 | 0.75 | 0.21 | 0.45 | 0.41 | 0.45 | 0.21 | 1.00 |
| insight_global | 544.00 | 0.75 | 0.21 | 0.45 | 0.41 | 0.45 | 0.21 | 1.00 |
| predicate_relax | 209.00 | 0.98 | 0.02 | 0.19 | 0.02 | 0.48 | 0.02 | 1.00 |
| random | 544.00 | 0.99 | 0.01 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.58 | 0.41 |
| current | 0.00 | 0.01 | 0.99 |
| goal_recog | 0.01 | 0.38 | 0.61 |
| insight_generic | 0.04 | 0.29 | 0.67 |
| insight_global | 0.04 | 0.83 | 0.13 |
| predicate_relax | 0.01 | 0.10 | 0.89 |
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
    GP   NaN       290    0.038      0.152

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

