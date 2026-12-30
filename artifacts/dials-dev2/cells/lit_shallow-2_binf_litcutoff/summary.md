# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=140 sessions; best trajectory goal_recog 0.39 vs best reference insight_global 0.08 (gap +0.31, p=1.73e-13); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.03 |
| goal_recog | 0.47 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.16 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.06 |
| goal_recog | 0.59 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.28 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.39 |
| goal_recog | 0.63 |
| insight_generic | 0.26 |
| insight_global | 0.29 |
| predicate_relax | 0.44 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.22 | 0.27 | 0.28 | 0.41 | 0.51 |
| ('GP', 'current') | 0.03 | 0.04 | 0.03 | 0.07 | 0.06 |
| ('GP', 'goal_recog') | 0.27 | 0.35 | 0.44 | 0.51 | 0.58 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.03 | 0.12 | 0.09 | 0.23 | 0.26 |
| ('GP', 'random') | 0.01 | 0.01 | 0.02 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1050.00 | 0.32 | 0.71 | 0.11 | 0.69 | 0.43 | 0.50 | 1.00 |
| current | 1101.00 | 0.95 | 0.06 | 1.00 | 0.04 | 1.00 | 0.06 | 1.00 |
| goal_recog | 1816.00 | 0.39 | 0.73 | 0.33 | 0.55 | 0.70 | 0.41 | 1.00 |
| insight_generic | 1816.00 | 0.97 | 0.02 | 0.29 | 0.05 | 0.54 | 0.03 | 1.00 |
| insight_global | 1816.00 | 0.93 | 0.02 | 0.29 | 0.13 | 0.54 | 0.10 | 1.00 |
| predicate_relax | 1101.00 | 0.64 | 0.32 | 0.21 | 0.34 | 0.49 | 0.25 | 1.00 |
| random | 1816.00 | 0.99 | 0.01 | 0.78 | 0.01 | 0.78 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.31 | 0.51 |
| current | 0.06 | 0.03 | 0.91 |
| goal_recog | 0.19 | 0.43 | 0.38 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.13 | 0.09 | 0.78 |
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
    GP   NaN       161    0.963      0.727

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

