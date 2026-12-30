# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=73 sessions; best trajectory attention_belief 0.38 vs best reference current 0.09 (gap +0.29, p=7.27e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.07 |
| goal_recog | 0.15 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.73 |
| current | 0.13 |
| goal_recog | 0.26 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.29 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.31 |
| goal_recog | 0.30 |
| insight_generic | 0.26 |
| insight_global | 0.28 |
| predicate_relax | 0.38 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.54 | 0.49 | 0.45 | 0.45 | 0.71 |
| ('GP', 'current') | 0.11 | 0.10 | 0.10 | 0.09 | 0.12 |
| ('GP', 'goal_recog') | 0.34 | 0.28 | 0.30 | 0.27 | 0.26 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.12 | 0.10 | 0.13 | 0.15 | 0.28 |
| ('GP', 'random') | 0.01 | 0.00 | 0.04 | 0.02 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 446.00 | 0.42 | 0.69 | 0.16 | 0.52 | 0.28 | 0.46 | 1.00 |
| current | 459.00 | 0.88 | 0.12 | 1.00 | 0.13 | 1.00 | 0.11 | 1.00 |
| goal_recog | 527.00 | 0.71 | 0.27 | 0.41 | 0.27 | 0.71 | 0.28 | 1.00 |
| insight_generic | 527.00 | 0.96 | 0.04 | 0.36 | 0.04 | 0.59 | 0.02 | 1.00 |
| insight_global | 527.00 | 0.95 | 0.04 | 0.36 | 0.05 | 0.59 | 0.05 | 1.00 |
| predicate_relax | 459.00 | 0.78 | 0.20 | 0.21 | 0.17 | 0.50 | 0.17 | 1.00 |
| random | 527.00 | 0.98 | 0.02 | 0.81 | 0.02 | 0.81 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.39 | 0.39 |
| current | 0.11 | 0.03 | 0.86 |
| goal_recog | 0.13 | 0.38 | 0.49 |
| insight_generic | 0.01 | 0.40 | 0.60 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.07 | 0.09 | 0.84 |
| random | 0.00 | 0.05 | 0.95 |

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
    GP   NaN       161     0.59      0.538

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

