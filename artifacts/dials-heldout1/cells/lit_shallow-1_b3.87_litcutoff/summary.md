# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=243 sessions; best trajectory attention_belief 0.37 vs best reference insight_global 0.09 (gap +0.27, p=2.98e-17); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.06 |
| goal_recog | 0.28 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.16 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| current | 0.08 |
| goal_recog | 0.40 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.20 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.38 |
| goal_recog | 0.44 |
| insight_generic | 0.26 |
| insight_global | 0.34 |
| predicate_relax | 0.45 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.44 | 0.38 | 0.41 | 0.41 | 0.61 |
| ('GP', 'current') | 0.08 | 0.07 | 0.07 | 0.07 | 0.08 |
| ('GP', 'goal_recog') | 0.27 | 0.26 | 0.31 | 0.31 | 0.38 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.15 | 0.14 | 0.20 |
| ('GP', 'random') | 0.04 | 0.03 | 0.03 | 0.04 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2537.00 | 0.47 | 0.58 | 0.21 | 0.49 | 0.50 | 0.40 | 1.00 |
| current | 2707.00 | 0.94 | 0.08 | 1.00 | 0.07 | 1.00 | 0.07 | 1.00 |
| goal_recog | 3318.00 | 0.67 | 0.36 | 0.44 | 0.26 | 0.76 | 0.23 | 1.00 |
| insight_generic | 3318.00 | 0.98 | 0.01 | 0.40 | 0.02 | 0.60 | 0.02 | 1.00 |
| insight_global | 3318.00 | 0.94 | 0.09 | 0.40 | 0.08 | 0.60 | 0.06 | 1.00 |
| predicate_relax | 2707.00 | 0.80 | 0.17 | 0.18 | 0.17 | 0.41 | 0.16 | 1.00 |
| random | 3318.00 | 0.98 | 0.02 | 0.73 | 0.02 | 0.73 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.41 | 0.41 |
| current | 0.07 | 0.10 | 0.83 |
| goal_recog | 0.10 | 0.44 | 0.46 |
| insight_generic | 0.00 | 0.32 | 0.68 |
| insight_global | 0.01 | 0.67 | 0.32 |
| predicate_relax | 0.07 | 0.14 | 0.79 |
| random | 0.00 | 0.07 | 0.93 |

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
    GP   NaN       321    0.966      0.637

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

