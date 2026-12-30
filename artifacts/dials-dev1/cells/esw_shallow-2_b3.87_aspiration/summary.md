# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=45 sessions; best trajectory goal_recog 0.47 vs best reference insight_global 0.09 (gap +0.38, p=4.13e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.02 |
| goal_recog | 0.69 |
| insight_generic | 0.02 |
| insight_global | 0.09 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| current | 0.02 |
| goal_recog | 0.71 |
| insight_generic | 0.02 |
| insight_global | 0.09 |
| predicate_relax | 0.18 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.46 |
| goal_recog | 0.77 |
| insight_generic | 0.23 |
| insight_global | 0.29 |
| predicate_relax | 0.46 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.18 | 0.20 | 0.31 | 0.29 | 0.49 |
| ('GP', 'current') | 0.02 | 0.02 | 0.02 | 0.04 | 0.02 |
| ('GP', 'goal_recog') | 0.22 | 0.42 | 0.53 | 0.60 | 0.71 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.02 | 0.04 | 0.09 | 0.09 | 0.13 |
| ('GP', 'random') | 0.02 | 0.00 | 0.04 | 0.02 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 305.00 | 0.18 | 0.95 | 0.07 | 0.87 | 0.23 | 0.57 | 0.99 |
| current | 312.00 | 0.99 | 0.00 | 1.00 | 0.03 | 1.00 | 0.02 | 1.00 |
| goal_recog | 695.00 | 0.30 | 0.85 | 0.03 | 0.67 | 0.30 | 0.47 | 1.00 |
| insight_generic | 695.00 | 0.98 | 0.00 | 0.28 | 0.00 | 0.55 | 0.04 | 1.00 |
| insight_global | 695.00 | 0.90 | 0.09 | 0.28 | 0.12 | 0.55 | 0.10 | 1.00 |
| predicate_relax | 312.00 | 0.76 | 0.18 | 0.26 | 0.26 | 0.53 | 0.17 | 1.00 |
| random | 695.00 | 0.99 | 0.00 | 0.98 | 0.01 | 0.98 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.29 | 0.35 | 0.36 |
| current | 0.02 | 0.01 | 0.97 |
| goal_recog | 0.25 | 0.31 | 0.45 |
| insight_generic | 0.01 | 0.41 | 0.58 |
| insight_global | 0.02 | 0.79 | 0.19 |
| predicate_relax | 0.10 | 0.11 | 0.79 |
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
    GP   NaN       161     0.28      0.582

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

