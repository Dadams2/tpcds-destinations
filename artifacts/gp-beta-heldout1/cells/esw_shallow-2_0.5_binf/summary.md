# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=152 sessions; best trajectory goal_recog 0.55 vs best reference insight_global 0.10 (gap +0.45, p=2.34e-18); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.14 |
| goal_recog | 0.82 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.34 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| current | 0.11 |
| goal_recog | 0.84 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.49 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.49 |
| goal_recog | 0.87 |
| insight_generic | 0.24 |
| insight_global | 0.30 |
| predicate_relax | 0.58 |
| random | 0.39 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.10 | 0.15 | 0.25 | 0.29 | 0.51 |
| ('GP', 'current') | 0.02 | 0.01 | 0.01 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.31 | 0.46 | 0.55 | 0.72 | 0.84 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.04 | 0.11 | 0.15 | 0.20 | 0.32 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.00 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1318.00 | 0.21 | 0.90 | 0.12 | 0.80 | 0.31 | 0.60 | 0.98 |
| current | 1374.00 | 0.90 | 0.13 | 1.00 | 0.11 | 1.00 | 0.08 | 1.00 |
| goal_recog | 3456.00 | 0.17 | 0.93 | 0.11 | 0.84 | 0.34 | 0.63 | 1.00 |
| insight_generic | 3456.00 | 0.96 | 0.02 | 0.31 | 0.07 | 0.61 | 0.06 | 1.00 |
| insight_global | 3456.00 | 0.94 | 0.02 | 0.31 | 0.09 | 0.61 | 0.09 | 1.00 |
| predicate_relax | 1374.00 | 0.42 | 0.66 | 0.19 | 0.59 | 0.51 | 0.38 | 1.00 |
| random | 3456.00 | 0.99 | 0.01 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.36 | 0.41 |
| current | 0.08 | 0.01 | 0.91 |
| goal_recog | 0.31 | 0.34 | 0.34 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.20 | 0.15 | 0.65 |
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
    GP   NaN       294    0.517      0.617

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

