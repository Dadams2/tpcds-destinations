# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=80 sessions; best trajectory goal_recog 0.17 vs best reference insight_generic 0.06 (gap +0.11, p=0.00612); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.16 |
| insight_generic | 0.06 |
| insight_global | 0.06 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.06 |
| goal_recog | 0.28 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.09 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.29 |
| goal_recog | 0.42 |
| insight_generic | 0.25 |
| insight_global | 0.32 |
| predicate_relax | 0.28 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.14 | 0.11 | 0.19 | 0.13 | 0.21 |
| ('GP', 'current') | 0.02 | 0.02 | 0.03 | 0.04 | 0.06 |
| ('GP', 'goal_recog') | 0.19 | 0.21 | 0.29 | 0.23 | 0.28 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.02 | 0.02 | 0.04 | 0.06 | 0.09 |
| ('GP', 'random') | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 279.00 | 0.83 | 0.20 | 0.14 | 0.16 | 0.32 | 0.12 | 0.99 |
| current | 291.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 662.00 | 0.88 | 0.14 | 0.31 | 0.13 | 0.63 | 0.12 | 1.00 |
| insight_generic | 662.00 | 0.98 | 0.00 | 0.29 | 0.03 | 0.59 | 0.04 | 1.00 |
| insight_global | 662.00 | 0.98 | 0.00 | 0.29 | 0.03 | 0.59 | 0.04 | 1.00 |
| predicate_relax | 291.00 | 0.96 | 0.03 | 0.26 | 0.05 | 0.52 | 0.02 | 1.00 |
| random | 662.00 | 1.00 | 0.00 | 0.87 | 0.00 | 0.87 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.04 | 0.47 | 0.48 |
| current | 0.00 | 0.02 | 0.98 |
| goal_recog | 0.04 | 0.34 | 0.62 |
| insight_generic | 0.01 | 0.34 | 0.65 |
| insight_global | 0.01 | 0.69 | 0.31 |
| predicate_relax | 0.01 | 0.12 | 0.87 |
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
    GP   NaN       321     0.28      0.354

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

