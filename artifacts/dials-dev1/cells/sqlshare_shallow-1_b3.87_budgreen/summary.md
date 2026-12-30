# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.85 vs best reference current 0.09 (gap +0.76, p=0.00391); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.09 |
| goal_recog | 0.82 |
| insight_generic | 0.09 |
| insight_global | 0.09 |
| predicate_relax | 0.09 |
| random | 0.09 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.93 |
| current | 0.07 |
| goal_recog | 0.93 |
| insight_generic | 0.07 |
| insight_global | 0.13 |
| predicate_relax | 0.07 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| current | 0.51 |
| goal_recog | 0.74 |
| insight_generic | 0.25 |
| insight_global | 0.27 |
| predicate_relax | 0.55 |
| random | 0.46 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.87 | 0.87 | 0.87 | 0.87 | 0.93 |
| ('GP', 'current') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.93 | 0.93 | 0.87 | 0.87 | 0.93 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('GP', 'predicate_relax') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.07 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 23.00 | 0.10 | 1.00 | 0.11 | 0.83 | 0.48 | 0.87 | 0.71 |
| current | 23.00 | 0.62 | 0.50 | 1.00 | 0.25 | 1.00 | 0.13 | 1.00 |
| goal_recog | 24.00 | 0.34 | 0.50 | 0.78 | 0.75 | 0.88 | 0.88 | 0.99 |
| insight_generic | 24.00 | 0.97 | 0.00 | 0.37 | 0.00 | 0.37 | 0.04 | 0.92 |
| insight_global | 24.00 | 0.97 | 0.00 | 0.37 | 0.00 | 0.37 | 0.04 | 0.92 |
| predicate_relax | 23.00 | 0.78 | 0.50 | 1.00 | 0.25 | 1.00 | 0.13 | 1.00 |
| random | 24.00 | 0.91 | 0.17 | 0.86 | 0.08 | 0.86 | 0.04 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.50 | 0.19 | 0.30 |
| current | 0.13 | 0.00 | 0.87 |
| goal_recog | 0.51 | 0.19 | 0.30 |
| insight_generic | 0.01 | 0.39 | 0.60 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.10 | 0.00 | 0.90 |
| random | 0.01 | 0.06 | 0.93 |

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
    GP   NaN       161    0.174      0.544

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

