# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=158 sessions; best trajectory goal_recog 0.66 vs best reference insight_global 0.11 (gap +0.55, p=3.79e-19); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.09 |
| goal_recog | 0.70 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.20 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.13 |
| goal_recog | 0.72 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.20 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| current | 0.55 |
| goal_recog | 0.76 |
| insight_generic | 0.24 |
| insight_global | 0.29 |
| predicate_relax | 0.59 |
| random | 0.47 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.64 | 0.47 | 0.43 | 0.49 | 0.69 |
| ('GP', 'current') | 0.14 | 0.08 | 0.08 | 0.08 | 0.09 |
| ('GP', 'goal_recog') | 0.73 | 0.65 | 0.66 | 0.65 | 0.69 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.16 | 0.14 | 0.13 | 0.14 | 0.17 |
| ('GP', 'random') | 0.04 | 0.02 | 0.03 | 0.05 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1831.00 | 0.20 | 0.85 | 0.14 | 0.83 | 0.39 | 0.61 | 1.00 |
| current | 1838.00 | 0.86 | 0.19 | 1.00 | 0.14 | 1.00 | 0.14 | 1.00 |
| goal_recog | 3090.00 | 0.34 | 0.74 | 0.24 | 0.65 | 0.66 | 0.59 | 1.00 |
| insight_generic | 3090.00 | 0.96 | 0.04 | 0.30 | 0.07 | 0.51 | 0.05 | 1.00 |
| insight_global | 3090.00 | 0.92 | 0.11 | 0.30 | 0.11 | 0.51 | 0.10 | 1.00 |
| predicate_relax | 1838.00 | 0.70 | 0.33 | 0.21 | 0.30 | 1.00 | 0.23 | 1.00 |
| random | 3090.00 | 0.97 | 0.03 | 0.90 | 0.02 | 0.90 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.29 | 0.43 |
| current | 0.14 | 0.01 | 0.85 |
| goal_recog | 0.28 | 0.28 | 0.44 |
| insight_generic | 0.01 | 0.42 | 0.56 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.16 | 0.05 | 0.79 |
| random | 0.01 | 0.03 | 0.97 |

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
    GP   NaN       313    0.601      0.635

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

