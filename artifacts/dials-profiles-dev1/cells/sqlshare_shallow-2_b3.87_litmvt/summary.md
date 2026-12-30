# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory attention_belief 0.50 vs best reference insight_generic 0.17 (gap +0.33, p=0.438); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.17 |
| insight_generic | 0.17 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.00 |
| goal_recog | 0.56 |
| insight_generic | 0.11 |
| insight_global | 0.11 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.30 |
| goal_recog | 0.50 |
| insight_generic | 0.33 |
| insight_global | 0.38 |
| predicate_relax | 0.30 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.78 | 0.78 | 0.56 | 0.78 | 0.78 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.67 | 0.67 | 0.44 | 0.56 | 0.56 |
| ('GP', 'insight_generic') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 8.00 | 0.57 | 0.00 | 0.05 | 0.50 | 0.25 | 0.62 | 0.26 |
| current | 8.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 11.00 | 0.47 | 0.67 | 0.20 | 0.50 | 0.36 | 0.27 | 0.90 |
| insight_generic | 11.00 | 0.92 | 0.00 | 0.29 | 0.17 | 0.38 | 0.09 | 0.92 |
| insight_global | 11.00 | 0.92 | 0.00 | 0.29 | 0.17 | 0.38 | 0.09 | 0.92 |
| predicate_relax | 8.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 11.00 | 1.00 | 0.00 | 0.98 | 0.00 | 0.98 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.50 | 0.38 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.11 | 0.29 | 0.60 |
| insight_generic | 0.02 | 0.53 | 0.46 |
| insight_global | 0.02 | 0.85 | 0.13 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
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
    GP   NaN       313    0.029      0.646

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

