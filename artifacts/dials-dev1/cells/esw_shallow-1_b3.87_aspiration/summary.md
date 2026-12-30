# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=47 sessions; best trajectory goal_recog 0.64 vs best reference insight_global 0.06 (gap +0.58, p=1.67e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.09 |
| goal_recog | 0.68 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.17 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.76 |
| current | 0.06 |
| goal_recog | 0.69 |
| insight_generic | 0.02 |
| insight_global | 0.08 |
| predicate_relax | 0.20 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.44 |
| goal_recog | 0.70 |
| insight_generic | 0.21 |
| insight_global | 0.25 |
| predicate_relax | 0.46 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.57 | 0.45 | 0.51 | 0.55 | 0.63 |
| ('GP', 'current') | 0.08 | 0.04 | 0.02 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.67 | 0.61 | 0.65 | 0.74 | 0.69 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.06 | 0.04 | 0.08 | 0.16 | 0.18 |
| ('GP', 'random') | 0.00 | 0.02 | 0.06 | 0.10 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 305.00 | 0.12 | 0.92 | 0.17 | 0.88 | 0.31 | 0.68 | 0.96 |
| current | 311.00 | 0.91 | 0.17 | 1.00 | 0.10 | 1.00 | 0.05 | 1.00 |
| goal_recog | 542.00 | 0.31 | 0.73 | 0.10 | 0.63 | 0.39 | 0.61 | 0.98 |
| insight_generic | 542.00 | 0.99 | 0.00 | 0.41 | 0.03 | 0.61 | 0.01 | 1.00 |
| insight_global | 542.00 | 0.95 | 0.00 | 0.41 | 0.10 | 0.61 | 0.07 | 1.00 |
| predicate_relax | 311.00 | 0.82 | 0.14 | 0.23 | 0.17 | 0.50 | 0.13 | 1.00 |
| random | 542.00 | 0.98 | 0.03 | 0.93 | 0.03 | 0.93 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.36 | 0.29 | 0.35 |
| current | 0.05 | 0.00 | 0.95 |
| goal_recog | 0.29 | 0.28 | 0.43 |
| insight_generic | 0.00 | 0.41 | 0.58 |
| insight_global | 0.01 | 0.86 | 0.13 |
| predicate_relax | 0.09 | 0.03 | 0.89 |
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
    GP   NaN       161    0.379      0.581

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

