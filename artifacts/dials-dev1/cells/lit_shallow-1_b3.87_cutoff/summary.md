# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=62 sessions; best trajectory attention_belief 0.45 vs best reference current 0.13 (gap +0.32, p=1.1e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.13 |
| goal_recog | 0.13 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.18 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.73 |
| current | 0.15 |
| goal_recog | 0.20 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.24 |
| random | 0.10 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.35 |
| goal_recog | 0.32 |
| insight_generic | 0.30 |
| insight_global | 0.30 |
| predicate_relax | 0.42 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.73 | 0.52 | 0.49 | 0.47 | 0.58 |
| ('GP', 'current') | 0.14 | 0.10 | 0.18 | 0.11 | 0.13 |
| ('GP', 'goal_recog') | 0.45 | 0.24 | 0.27 | 0.25 | 0.20 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.15 | 0.10 | 0.20 | 0.13 | 0.20 |
| ('GP', 'random') | 0.01 | 0.00 | 0.10 | 0.03 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 703.00 | 0.37 | 0.75 | 0.16 | 0.58 | 0.36 | 0.48 | 1.00 |
| current | 721.00 | 0.81 | 0.29 | 1.00 | 0.14 | 1.00 | 0.15 | 1.00 |
| goal_recog | 917.00 | 0.89 | 0.11 | 0.48 | 0.10 | 0.71 | 0.17 | 1.00 |
| insight_generic | 917.00 | 0.98 | 0.02 | 0.31 | 0.01 | 0.37 | 0.03 | 1.00 |
| insight_global | 917.00 | 0.92 | 0.02 | 0.31 | 0.12 | 0.37 | 0.10 | 1.00 |
| predicate_relax | 721.00 | 0.77 | 0.22 | 0.20 | 0.21 | 0.45 | 0.19 | 1.00 |
| random | 917.00 | 0.96 | 0.05 | 0.77 | 0.03 | 0.77 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.41 | 0.38 |
| current | 0.15 | 0.09 | 0.76 |
| goal_recog | 0.09 | 0.39 | 0.52 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.07 | 0.13 | 0.80 |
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
    GP   NaN       161    0.522      0.499

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

