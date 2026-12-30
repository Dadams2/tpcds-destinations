# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=140 sessions; best trajectory goal_recog 0.28 vs best reference insight_global 0.08 (gap +0.20, p=8.4e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.06 |
| goal_recog | 0.36 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.12 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.14 |
| goal_recog | 0.58 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.21 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.41 |
| goal_recog | 0.56 |
| insight_generic | 0.28 |
| insight_global | 0.37 |
| predicate_relax | 0.42 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.16 | 0.19 | 0.28 | 0.29 | 0.58 |
| ('GP', 'current') | 0.05 | 0.05 | 0.07 | 0.10 | 0.13 |
| ('GP', 'goal_recog') | 0.20 | 0.24 | 0.38 | 0.40 | 0.58 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.05 | 0.07 | 0.11 | 0.12 | 0.20 |
| ('GP', 'random') | 0.03 | 0.03 | 0.02 | 0.04 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 490.00 | 0.46 | 0.54 | 0.14 | 0.58 | 0.31 | 0.39 | 0.99 |
| current | 494.00 | 0.95 | 0.08 | 1.00 | 0.06 | 1.00 | 0.07 | 1.00 |
| goal_recog | 972.00 | 0.54 | 0.58 | 0.30 | 0.42 | 0.66 | 0.30 | 1.00 |
| insight_generic | 972.00 | 0.96 | 0.02 | 0.31 | 0.06 | 0.60 | 0.06 | 1.00 |
| insight_global | 972.00 | 0.95 | 0.02 | 0.31 | 0.06 | 0.60 | 0.09 | 1.00 |
| predicate_relax | 494.00 | 0.78 | 0.21 | 0.21 | 0.21 | 0.48 | 0.16 | 1.00 |
| random | 972.00 | 0.99 | 0.01 | 0.87 | 0.01 | 0.87 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.41 | 0.44 |
| current | 0.07 | 0.02 | 0.91 |
| goal_recog | 0.14 | 0.38 | 0.49 |
| insight_generic | 0.01 | 0.32 | 0.67 |
| insight_global | 0.02 | 0.65 | 0.34 |
| predicate_relax | 0.06 | 0.09 | 0.85 |
| random | 0.00 | 0.02 | 0.97 |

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
    GP   NaN       321     0.47      0.633

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

