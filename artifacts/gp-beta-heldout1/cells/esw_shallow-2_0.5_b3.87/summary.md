# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=128 sessions; best trajectory goal_recog 0.51 vs best reference insight_global 0.09 (gap +0.42, p=2.17e-14); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.09 |
| goal_recog | 0.73 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.16 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.14 |
| goal_recog | 0.73 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.35 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.45 |
| goal_recog | 0.82 |
| insight_generic | 0.26 |
| insight_global | 0.30 |
| predicate_relax | 0.48 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.12 | 0.18 | 0.23 | 0.27 | 0.41 |
| ('GP', 'current') | 0.02 | 0.04 | 0.04 | 0.08 | 0.12 |
| ('GP', 'goal_recog') | 0.27 | 0.45 | 0.56 | 0.62 | 0.73 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.05 | 0.08 | 0.07 | 0.13 | 0.24 |
| ('GP', 'random') | 0.00 | 0.01 | 0.02 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1311.00 | 0.29 | 0.81 | 0.15 | 0.74 | 0.29 | 0.48 | 0.98 |
| current | 1351.00 | 0.88 | 0.10 | 1.00 | 0.10 | 1.00 | 0.07 | 1.00 |
| goal_recog | 3296.00 | 0.20 | 0.91 | 0.13 | 0.82 | 0.47 | 0.58 | 1.00 |
| insight_generic | 3296.00 | 0.91 | 0.00 | 0.31 | 0.16 | 0.69 | 0.10 | 1.00 |
| insight_global | 3296.00 | 0.90 | 0.00 | 0.31 | 0.16 | 0.69 | 0.12 | 1.00 |
| predicate_relax | 1351.00 | 0.75 | 0.23 | 0.19 | 0.26 | 0.43 | 0.20 | 1.00 |
| random | 3296.00 | 0.98 | 0.02 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.35 | 0.42 |
| current | 0.07 | 0.01 | 0.92 |
| goal_recog | 0.31 | 0.29 | 0.40 |
| insight_generic | 0.02 | 0.42 | 0.56 |
| insight_global | 0.03 | 0.80 | 0.17 |
| predicate_relax | 0.10 | 0.09 | 0.81 |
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
    GP   NaN       294    0.435      0.538

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

