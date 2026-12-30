# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=79 sessions; best trajectory goal_recog 0.31 vs best reference insight_global 0.10 (gap +0.21, p=0.00035); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.06 |
| goal_recog | 0.47 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.20 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.07 |
| goal_recog | 0.65 |
| insight_generic | 0.07 |
| insight_global | 0.09 |
| predicate_relax | 0.21 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.48 |
| goal_recog | 0.67 |
| insight_generic | 0.26 |
| insight_global | 0.29 |
| predicate_relax | 0.55 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.06 | 0.08 | 0.22 | 0.34 | 0.55 |
| ('GP', 'current') | 0.00 | 0.02 | 0.01 | 0.05 | 0.07 |
| ('GP', 'goal_recog') | 0.18 | 0.23 | 0.33 | 0.48 | 0.60 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.00 | 0.02 | 0.07 | 0.18 | 0.22 |
| ('GP', 'random') | 0.00 | 0.01 | 0.02 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 144.00 | 0.36 | 0.81 | 0.08 | 0.67 | 0.26 | 0.47 | 0.99 |
| current | 152.00 | 0.89 | 0.18 | 1.00 | 0.09 | 1.00 | 0.14 | 1.00 |
| goal_recog | 546.00 | 0.66 | 0.36 | 0.36 | 0.33 | 0.68 | 0.28 | 1.00 |
| insight_generic | 546.00 | 0.94 | 0.06 | 0.18 | 0.07 | 0.52 | 0.08 | 1.00 |
| insight_global | 546.00 | 0.94 | 0.06 | 0.18 | 0.08 | 0.52 | 0.09 | 1.00 |
| predicate_relax | 152.00 | 0.55 | 0.47 | 0.27 | 0.46 | 0.87 | 0.35 | 1.00 |
| random | 546.00 | 0.99 | 0.01 | 0.81 | 0.01 | 0.81 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.49 | 0.30 |
| current | 0.14 | 0.29 | 0.57 |
| goal_recog | 0.10 | 0.68 | 0.22 |
| insight_generic | 0.01 | 0.47 | 0.51 |
| insight_global | 0.02 | 0.81 | 0.17 |
| predicate_relax | 0.19 | 0.31 | 0.51 |
| random | 0.00 | 0.09 | 0.91 |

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
    GP   NaN       161    0.528      0.722

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

