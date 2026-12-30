# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=122 sessions; best trajectory attention_belief 0.41 vs best reference insight_global 0.09 (gap +0.32, p=5.35e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.07 |
| goal_recog | 0.25 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.24 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.13 |
| goal_recog | 0.40 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.42 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.37 |
| goal_recog | 0.45 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.43 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.49 | 0.50 | 0.50 | 0.53 | 0.73 |
| ('GP', 'current') | 0.13 | 0.09 | 0.12 | 0.10 | 0.12 |
| ('GP', 'goal_recog') | 0.48 | 0.37 | 0.40 | 0.36 | 0.40 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.23 | 0.25 | 0.20 | 0.27 | 0.38 |
| ('GP', 'random') | 0.03 | 0.07 | 0.02 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 890.00 | 0.26 | 0.83 | 0.13 | 0.72 | 0.28 | 0.52 | 1.00 |
| current | 933.00 | 0.91 | 0.12 | 1.00 | 0.09 | 1.00 | 0.09 | 1.00 |
| goal_recog | 1164.00 | 0.69 | 0.38 | 0.27 | 0.31 | 0.57 | 0.30 | 1.00 |
| insight_generic | 1164.00 | 0.97 | 0.02 | 0.29 | 0.06 | 0.52 | 0.04 | 1.00 |
| insight_global | 1164.00 | 0.92 | 0.02 | 0.29 | 0.13 | 0.52 | 0.10 | 1.00 |
| predicate_relax | 933.00 | 0.54 | 0.52 | 0.15 | 0.42 | 0.45 | 0.30 | 1.00 |
| random | 1164.00 | 0.97 | 0.03 | 0.81 | 0.04 | 0.81 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.26 | 0.31 | 0.43 |
| current | 0.09 | 0.02 | 0.89 |
| goal_recog | 0.16 | 0.36 | 0.48 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.03 | 0.81 | 0.16 |
| predicate_relax | 0.21 | 0.06 | 0.73 |
| random | 0.01 | 0.04 | 0.96 |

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
    GP   NaN       161    0.925      0.637

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

