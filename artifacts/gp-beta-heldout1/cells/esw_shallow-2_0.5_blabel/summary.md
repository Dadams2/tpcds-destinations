# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=29 sessions; best trajectory goal_recog 0.24 vs best reference insight_global 0.07 (gap +0.18, p=0.0113); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.07 |
| goal_recog | 0.41 |
| insight_generic | 0.03 |
| insight_global | 0.07 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.10 |
| goal_recog | 0.45 |
| insight_generic | 0.03 |
| insight_global | 0.07 |
| predicate_relax | 0.24 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.48 |
| goal_recog | 0.62 |
| insight_generic | 0.21 |
| insight_global | 0.28 |
| predicate_relax | 0.46 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.10 | 0.14 | 0.10 | 0.14 | 0.31 |
| ('GP', 'current') | 0.03 | 0.03 | 0.00 | 0.03 | 0.10 |
| ('GP', 'goal_recog') | 0.10 | 0.24 | 0.28 | 0.34 | 0.41 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.03 | 0.07 | 0.07 | 0.07 | 0.14 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 357.00 | 0.60 | 0.48 | 0.19 | 0.47 | 0.35 | 0.24 | 0.99 |
| current | 382.00 | 0.95 | 0.00 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 737.00 | 0.75 | 0.26 | 0.26 | 0.31 | 0.55 | 0.21 | 1.00 |
| insight_generic | 737.00 | 0.93 | 0.00 | 0.11 | 0.03 | 0.41 | 0.11 | 1.00 |
| insight_global | 737.00 | 0.93 | 0.00 | 0.11 | 0.03 | 0.41 | 0.12 | 1.00 |
| predicate_relax | 382.00 | 0.94 | 0.03 | 0.30 | 0.08 | 0.56 | 0.08 | 1.00 |
| random | 737.00 | 0.99 | 0.01 | 0.93 | 0.02 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.39 | 0.51 |
| current | 0.06 | 0.02 | 0.92 |
| goal_recog | 0.09 | 0.29 | 0.61 |
| insight_generic | 0.02 | 0.54 | 0.44 |
| insight_global | 0.02 | 0.87 | 0.11 |
| predicate_relax | 0.02 | 0.07 | 0.90 |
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
    GP   NaN       294    0.099      0.292

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

