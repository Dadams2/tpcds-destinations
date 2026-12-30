# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=12 sessions; best trajectory attention_belief 0.90 vs best reference insight_generic 0.17 (gap +0.74, p=0.00391); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.08 |
| goal_recog | 0.58 |
| insight_generic | 0.17 |
| insight_global | 0.17 |
| predicate_relax | 0.08 |
| random | 0.08 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.08 |
| goal_recog | 0.54 |
| insight_generic | 0.15 |
| insight_global | 0.15 |
| predicate_relax | 0.08 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.70 |
| current | 0.61 |
| goal_recog | 0.62 |
| insight_generic | 0.46 |
| insight_global | 0.48 |
| predicate_relax | 0.66 |
| random | 0.51 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.92 | 0.92 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.31 | 0.46 | 0.61 | 0.61 | 0.54 |
| ('GP', 'insight_generic') | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 |
| ('GP', 'insight_global') | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'random') | 0.00 | 0.00 | 0.15 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 65.00 | 0.10 | 0.94 | 0.16 | 0.94 | 0.21 | 0.95 | 0.81 |
| current | 65.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.01 | 1.00 |
| goal_recog | 65.00 | 0.28 | 0.81 | 0.16 | 0.66 | 0.51 | 0.58 | 0.90 |
| insight_generic | 65.00 | 0.73 | 0.19 | 0.18 | 0.44 | 0.33 | 0.25 | 1.00 |
| insight_global | 65.00 | 0.73 | 0.19 | 0.18 | 0.44 | 0.33 | 0.25 | 1.00 |
| predicate_relax | 65.00 | 0.97 | 0.06 | 0.21 | 0.03 | 0.34 | 0.01 | 0.89 |
| random | 65.00 | 0.93 | 0.12 | 0.80 | 0.06 | 0.80 | 0.05 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.39 | 0.27 | 0.34 |
| current | 0.01 | 0.00 | 0.98 |
| goal_recog | 0.17 | 0.35 | 0.49 |
| insight_generic | 0.05 | 0.55 | 0.40 |
| insight_global | 0.05 | 0.81 | 0.14 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
| random | 0.01 | 0.05 | 0.94 |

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
    GP   NaN        95    0.179       0.46

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

