# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=29 sessions; best trajectory goal_recog 0.23 vs best reference insight_generic 0.10 (gap +0.12, p=0.0229); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.14 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.03 |
| goal_recog | 0.21 |
| insight_generic | 0.09 |
| insight_global | 0.12 |
| predicate_relax | 0.06 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.24 |
| goal_recog | 0.33 |
| insight_generic | 0.29 |
| insight_global | 0.27 |
| predicate_relax | 0.23 |
| random | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.30 | 0.24 | 0.21 | 0.18 | 0.18 |
| ('GP', 'current') | 0.03 | 0.00 | 0.00 | 0.03 | 0.03 |
| ('GP', 'goal_recog') | 0.46 | 0.33 | 0.30 | 0.27 | 0.21 |
| ('GP', 'insight_generic') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.03 | 0.00 | 0.06 | 0.03 | 0.03 |
| ('GP', 'random') | 0.06 | 0.03 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 430.00 | 0.76 | 0.24 | 0.23 | 0.22 | 0.41 | 0.13 | 0.99 |
| current | 448.00 | 0.99 | 0.00 | 1.00 | 0.01 | 1.00 | 0.04 | 1.00 |
| goal_recog | 1026.00 | 0.90 | 0.05 | 0.13 | 0.11 | 0.41 | 0.18 | 1.00 |
| insight_generic | 1026.00 | 0.95 | 0.00 | 0.28 | 0.00 | 0.48 | 0.16 | 1.00 |
| insight_global | 1026.00 | 0.95 | 0.00 | 0.28 | 0.00 | 0.48 | 0.16 | 1.00 |
| predicate_relax | 448.00 | 0.94 | 0.05 | 0.27 | 0.05 | 0.55 | 0.05 | 1.00 |
| random | 1026.00 | 0.99 | 0.01 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.51 | 0.43 |
| current | 0.04 | 0.04 | 0.92 |
| goal_recog | 0.06 | 0.34 | 0.60 |
| insight_generic | 0.03 | 0.40 | 0.57 |
| insight_global | 0.03 | 0.74 | 0.23 |
| predicate_relax | 0.03 | 0.14 | 0.83 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       313    0.173      0.196

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

