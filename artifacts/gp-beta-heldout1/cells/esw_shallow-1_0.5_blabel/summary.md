# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=38 sessions; best trajectory goal_recog 0.36 vs best reference current 0.08 (gap +0.28, p=6.06e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.08 |
| goal_recog | 0.39 |
| insight_generic | 0.03 |
| insight_global | 0.08 |
| predicate_relax | 0.08 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| current | 0.18 |
| goal_recog | 0.39 |
| insight_generic | 0.03 |
| insight_global | 0.08 |
| predicate_relax | 0.13 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.42 |
| goal_recog | 0.53 |
| insight_generic | 0.24 |
| insight_global | 0.29 |
| predicate_relax | 0.41 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.26 | 0.16 | 0.24 | 0.34 | 0.53 |
| ('GP', 'current') | 0.16 | 0.08 | 0.03 | 0.08 | 0.16 |
| ('GP', 'goal_recog') | 0.32 | 0.37 | 0.32 | 0.37 | 0.37 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.16 | 0.08 | 0.03 | 0.03 | 0.13 |
| ('GP', 'random') | 0.03 | 0.08 | 0.03 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 450.00 | 0.63 | 0.34 | 0.21 | 0.43 | 0.39 | 0.27 | 1.00 |
| current | 468.00 | 0.94 | 0.02 | 1.00 | 0.04 | 1.00 | 0.07 | 1.00 |
| goal_recog | 885.00 | 0.73 | 0.32 | 0.18 | 0.25 | 0.45 | 0.27 | 1.00 |
| insight_generic | 885.00 | 0.94 | 0.00 | 0.20 | 0.07 | 0.41 | 0.09 | 1.00 |
| insight_global | 885.00 | 0.92 | 0.00 | 0.20 | 0.07 | 0.41 | 0.19 | 1.00 |
| predicate_relax | 468.00 | 0.93 | 0.05 | 0.25 | 0.09 | 0.50 | 0.10 | 1.00 |
| random | 885.00 | 0.98 | 0.01 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.33 | 0.55 |
| current | 0.07 | 0.00 | 0.92 |
| goal_recog | 0.12 | 0.22 | 0.66 |
| insight_generic | 0.02 | 0.53 | 0.45 |
| insight_global | 0.06 | 0.84 | 0.10 |
| predicate_relax | 0.04 | 0.06 | 0.91 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       294    0.139      0.296

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

