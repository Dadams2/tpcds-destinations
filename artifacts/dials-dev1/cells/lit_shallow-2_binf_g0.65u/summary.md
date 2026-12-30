# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory goal_recog 0.11 vs best reference insight_global 0.24 (gap -0.12, p=0.438); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.12 |
| current | 0.06 |
| goal_recog | 0.12 |
| insight_generic | 0.12 |
| insight_global | 0.24 |
| predicate_relax | 0.06 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.06 |
| insight_generic | 0.12 |
| insight_global | 0.24 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.20 |
| goal_recog | 0.24 |
| insight_generic | 0.27 |
| insight_global | 0.34 |
| predicate_relax | 0.24 |
| random | 0.19 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.06 | 0.12 | 0.00 | 0.06 | 0.00 |
| ('GP', 'current') | 0.06 | 0.06 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.12 | 0.12 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_generic') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'insight_global') | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 |
| ('GP', 'predicate_relax') | 0.06 | 0.06 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 44.00 | 0.83 | 0.27 | 0.22 | 0.23 | 0.34 | 0.11 | 0.80 |
| current | 44.00 | 0.97 | 0.00 | 1.00 | 0.04 | 1.00 | 0.02 | 1.00 |
| goal_recog | 106.00 | 0.90 | 0.15 | 0.51 | 0.07 | 0.70 | 0.07 | 1.00 |
| insight_generic | 106.00 | 0.91 | 0.00 | 0.30 | 0.13 | 0.38 | 0.11 | 0.90 |
| insight_global | 106.00 | 0.82 | 0.00 | 0.30 | 0.34 | 0.38 | 0.22 | 0.90 |
| predicate_relax | 44.00 | 0.99 | 0.00 | 0.14 | 0.00 | 0.31 | 0.02 | 1.00 |
| random | 106.00 | 1.00 | 0.00 | 0.88 | 0.00 | 0.88 | 0.00 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.04 | 0.61 | 0.34 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.03 | 0.35 | 0.62 |
| insight_generic | 0.02 | 0.51 | 0.47 |
| insight_global | 0.04 | 0.79 | 0.17 |
| predicate_relax | 0.01 | 0.18 | 0.81 |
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
    GP   NaN       161    0.106      0.182

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

