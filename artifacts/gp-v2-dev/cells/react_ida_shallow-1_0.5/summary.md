# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=8 sessions; best trajectory attention_belief 0.85 vs best reference current 0.25 (gap +0.60, p=0.0312); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.25 |
| goal_recog | 0.38 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.20 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.10 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.51 |
| goal_recog | 0.36 |
| insight_generic | 0.29 |
| insight_global | 0.33 |
| predicate_relax | 0.49 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.90 | 0.90 | 0.90 | 0.90 | 1.00 |
| ('GP', 'current') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 18.00 | 0.03 | 1.00 | 0.14 | 1.00 | 0.19 | 0.94 | 0.97 |
| current | 22.00 | 0.80 | 0.33 | 1.00 | 0.27 | 1.00 | 0.14 | 1.00 |
| goal_recog | 22.00 | 0.11 | 1.00 | 0.29 | 0.91 | 0.58 | 0.73 | 0.95 |
| insight_generic | 22.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.12 | 0.00 | 1.00 |
| insight_global | 22.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.12 | 0.00 | 1.00 |
| predicate_relax | 22.00 | 0.92 | 0.17 | 0.32 | 0.09 | 0.44 | 0.04 | 1.00 |
| random | 22.00 | 1.00 | 0.00 | 0.80 | 0.00 | 0.80 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.56 | 0.27 | 0.18 |
| current | 0.14 | 0.00 | 0.86 |
| goal_recog | 0.26 | 0.43 | 0.31 |
| insight_generic | 0.00 | 0.70 | 0.30 |
| insight_global | 0.00 | 0.93 | 0.07 |
| predicate_relax | 0.01 | 0.02 | 0.97 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       161    0.155      0.459

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

