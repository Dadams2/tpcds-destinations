# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory goal_recog 0.18 vs best reference insight_global 0.29 (gap -0.11, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.14 |
| goal_recog | 0.29 |
| insight_generic | 0.14 |
| insight_global | 0.29 |
| predicate_relax | 0.14 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.14 |
| goal_recog | 0.29 |
| insight_generic | 0.14 |
| insight_global | 0.29 |
| predicate_relax | 0.29 |
| random | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.40 |
| goal_recog | 0.36 |
| insight_generic | 0.41 |
| insight_global | 0.44 |
| predicate_relax | 0.50 |
| random | 0.49 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.29 | 0.14 | 0.14 |
| ('GP', 'current') | 0.00 | 0.00 | 0.14 | 0.14 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.29 | 0.29 | 0.29 |
| ('GP', 'insight_generic') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'insight_global') | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.14 | 0.14 | 0.14 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.14 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 73.00 | 0.64 | 0.44 | 0.19 | 0.39 | 0.55 | 0.19 | 0.98 |
| current | 73.00 | 0.91 | 0.00 | 1.00 | 0.14 | 1.00 | 0.11 | 1.00 |
| goal_recog | 153.00 | 0.89 | 0.08 | 0.41 | 0.07 | 0.62 | 0.09 | 1.00 |
| insight_generic | 153.00 | 0.84 | 0.00 | 0.08 | 0.34 | 0.29 | 0.17 | 0.70 |
| insight_global | 153.00 | 0.79 | 0.00 | 0.08 | 0.40 | 0.29 | 0.24 | 0.70 |
| predicate_relax | 73.00 | 0.94 | 0.00 | 0.19 | 0.11 | 0.34 | 0.07 | 1.00 |
| random | 153.00 | 0.99 | 0.00 | 0.91 | 0.03 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.30 | 0.62 |
| current | 0.11 | 0.00 | 0.89 |
| goal_recog | 0.04 | 0.23 | 0.73 |
| insight_generic | 0.03 | 0.57 | 0.39 |
| insight_global | 0.05 | 0.79 | 0.16 |
| predicate_relax | 0.02 | 0.07 | 0.91 |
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
    GP   NaN        95    0.074      0.288

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

