# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=165 sessions; best trajectory goal_recog 0.33 vs best reference insight_global 0.12 (gap +0.21, p=6.62e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.08 |
| goal_recog | 0.41 |
| insight_generic | 0.08 |
| insight_global | 0.12 |
| predicate_relax | 0.15 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.08 |
| goal_recog | 0.54 |
| insight_generic | 0.07 |
| insight_global | 0.12 |
| predicate_relax | 0.17 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.41 |
| goal_recog | 0.56 |
| insight_generic | 0.27 |
| insight_global | 0.35 |
| predicate_relax | 0.50 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.23 | 0.36 | 0.43 | 0.53 |
| ('GP', 'current') | 0.03 | 0.03 | 0.04 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.29 | 0.32 | 0.42 | 0.49 | 0.53 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.03 | 0.04 | 0.07 | 0.12 | 0.16 |
| ('GP', 'random') | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 500.00 | 0.49 | 0.55 | 0.12 | 0.52 | 0.31 | 0.33 | 1.00 |
| current | 538.00 | 0.93 | 0.07 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| goal_recog | 923.00 | 0.77 | 0.22 | 0.35 | 0.22 | 0.69 | 0.26 | 1.00 |
| insight_generic | 923.00 | 0.94 | 0.00 | 0.30 | 0.08 | 0.61 | 0.07 | 1.00 |
| insight_global | 923.00 | 0.92 | 0.02 | 0.30 | 0.09 | 0.61 | 0.12 | 1.00 |
| predicate_relax | 538.00 | 0.84 | 0.15 | 0.34 | 0.19 | 0.86 | 0.14 | 1.00 |
| random | 923.00 | 0.99 | 0.00 | 0.80 | 0.00 | 0.80 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.61 | 0.25 |
| current | 0.06 | 0.37 | 0.57 |
| goal_recog | 0.11 | 0.61 | 0.29 |
| insight_generic | 0.01 | 0.30 | 0.69 |
| insight_global | 0.02 | 0.63 | 0.34 |
| predicate_relax | 0.06 | 0.33 | 0.61 |
| random | 0.00 | 0.18 | 0.82 |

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
    GP   NaN       321    0.589      0.637

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

