# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=36 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.08 (gap +0.21, p=0.0284); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.00 |
| goal_recog | 0.36 |
| insight_generic | 0.00 |
| insight_global | 0.08 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.08 |
| goal_recog | 0.62 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.35 |
| goal_recog | 0.56 |
| insight_generic | 0.22 |
| insight_global | 0.26 |
| predicate_relax | 0.35 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.32 | 0.36 | 0.44 | 0.52 | 0.64 |
| ('GP', 'current') | 0.06 | 0.06 | 0.06 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.32 | 0.36 | 0.50 | 0.56 | 0.62 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.06 | 0.06 | 0.08 | 0.12 | 0.12 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 59.00 | 0.27 | 0.93 | 0.09 | 0.60 | 0.36 | 0.46 | 0.95 |
| current | 59.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.02 | 1.00 |
| goal_recog | 128.00 | 0.52 | 0.47 | 0.45 | 0.50 | 0.61 | 0.28 | 1.00 |
| insight_generic | 128.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.59 | 0.00 | 1.00 |
| insight_global | 128.00 | 0.93 | 0.00 | 0.37 | 0.16 | 0.59 | 0.13 | 1.00 |
| predicate_relax | 59.00 | 0.88 | 0.13 | 0.36 | 0.07 | 0.52 | 0.07 | 1.00 |
| random | 128.00 | 1.00 | 0.00 | 0.89 | 0.00 | 0.89 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.29 | 0.46 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.15 | 0.30 | 0.55 |
| insight_generic | 0.00 | 0.45 | 0.55 |
| insight_global | 0.03 | 0.89 | 0.08 |
| predicate_relax | 0.05 | 0.05 | 0.90 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       161    0.311      0.683

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

