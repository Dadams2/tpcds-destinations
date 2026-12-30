# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=68 sessions; best trajectory goal_recog 0.73 vs best reference current 0.05 (gap +0.68, p=4.19e-12); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.12 |
| goal_recog | 0.81 |
| insight_generic | 0.03 |
| insight_global | 0.04 |
| predicate_relax | 0.18 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.10 |
| goal_recog | 0.81 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.22 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.43 |
| goal_recog | 0.80 |
| insight_generic | 0.23 |
| insight_global | 0.23 |
| predicate_relax | 0.48 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.38 | 0.40 | 0.43 | 0.57 |
| ('GP', 'current') | 0.07 | 0.03 | 0.01 | 0.06 | 0.11 |
| ('GP', 'goal_recog') | 0.69 | 0.67 | 0.76 | 0.81 | 0.79 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.06 | 0.06 | 0.08 | 0.12 | 0.15 |
| ('GP', 'random') | 0.00 | 0.01 | 0.06 | 0.06 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 683.00 | 0.15 | 0.93 | 0.15 | 0.87 | 0.36 | 0.63 | 0.99 |
| current | 702.00 | 0.93 | 0.09 | 1.00 | 0.10 | 1.00 | 0.09 | 1.00 |
| goal_recog | 1463.00 | 0.11 | 0.98 | 0.15 | 0.89 | 0.46 | 0.76 | 1.00 |
| insight_generic | 1463.00 | 0.98 | 0.00 | 0.29 | 0.04 | 0.51 | 0.02 | 1.00 |
| insight_global | 1463.00 | 0.98 | 0.00 | 0.29 | 0.04 | 0.51 | 0.03 | 1.00 |
| predicate_relax | 702.00 | 0.80 | 0.21 | 0.21 | 0.19 | 0.49 | 0.15 | 1.00 |
| random | 1463.00 | 0.98 | 0.03 | 0.91 | 0.02 | 0.91 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.28 | 0.48 |
| current | 0.09 | 0.00 | 0.91 |
| goal_recog | 0.33 | 0.25 | 0.42 |
| insight_generic | 0.01 | 0.45 | 0.55 |
| insight_global | 0.01 | 0.78 | 0.21 |
| predicate_relax | 0.08 | 0.07 | 0.85 |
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
    GP   NaN       161    0.509      0.574

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

