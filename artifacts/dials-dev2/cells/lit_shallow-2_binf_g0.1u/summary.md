# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=68 sessions; best trajectory goal_recog 0.31 vs best reference insight_global 0.10 (gap +0.20, p=0.000895); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.16 |
| current | 0.00 |
| goal_recog | 0.32 |
| insight_generic | 0.07 |
| insight_global | 0.10 |
| predicate_relax | 0.07 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.04 |
| goal_recog | 0.37 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.22 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.33 |
| goal_recog | 0.49 |
| insight_generic | 0.29 |
| insight_global | 0.31 |
| predicate_relax | 0.35 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.22 | 0.21 | 0.20 | 0.24 | 0.34 |
| ('GP', 'current') | 0.05 | 0.06 | 0.04 | 0.02 | 0.04 |
| ('GP', 'goal_recog') | 0.32 | 0.33 | 0.34 | 0.39 | 0.38 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.05 | 0.11 | 0.11 | 0.15 | 0.21 |
| ('GP', 'random') | 0.00 | 0.02 | 0.01 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 275.00 | 0.53 | 0.56 | 0.10 | 0.49 | 0.38 | 0.33 | 0.99 |
| current | 276.00 | 0.94 | 0.03 | 1.00 | 0.04 | 1.00 | 0.11 | 1.00 |
| goal_recog | 537.00 | 0.66 | 0.38 | 0.13 | 0.37 | 0.39 | 0.32 | 1.00 |
| insight_generic | 537.00 | 0.93 | 0.07 | 0.17 | 0.09 | 0.38 | 0.07 | 1.00 |
| insight_global | 537.00 | 0.93 | 0.07 | 0.17 | 0.09 | 0.38 | 0.12 | 1.00 |
| predicate_relax | 276.00 | 0.70 | 0.33 | 0.15 | 0.33 | 0.39 | 0.24 | 1.00 |
| random | 537.00 | 0.99 | 0.00 | 0.85 | 0.01 | 0.85 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.42 | 0.45 |
| current | 0.11 | 0.03 | 0.85 |
| goal_recog | 0.14 | 0.43 | 0.43 |
| insight_generic | 0.01 | 0.48 | 0.51 |
| insight_global | 0.04 | 0.79 | 0.17 |
| predicate_relax | 0.10 | 0.22 | 0.68 |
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
    GP   NaN       161    0.509      0.509

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

