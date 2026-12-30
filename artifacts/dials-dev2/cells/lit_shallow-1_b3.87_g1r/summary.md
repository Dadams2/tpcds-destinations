# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=42 sessions; best trajectory attention_belief 0.30 vs best reference insight_global 0.12 (gap +0.19, p=0.0017); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.19 |
| current | 0.05 |
| goal_recog | 0.14 |
| insight_generic | 0.10 |
| insight_global | 0.12 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.07 |
| goal_recog | 0.14 |
| insight_generic | 0.09 |
| insight_global | 0.14 |
| predicate_relax | 0.12 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.31 |
| goal_recog | 0.30 |
| insight_generic | 0.31 |
| insight_global | 0.29 |
| predicate_relax | 0.35 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.37 | 0.26 | 0.19 | 0.26 |
| ('GP', 'current') | 0.07 | 0.07 | 0.05 | 0.05 | 0.07 |
| ('GP', 'goal_recog') | 0.19 | 0.21 | 0.14 | 0.12 | 0.12 |
| ('GP', 'insight_generic') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'predicate_relax') | 0.07 | 0.09 | 0.12 | 0.09 | 0.09 |
| ('GP', 'random') | 0.02 | 0.00 | 0.05 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 288.00 | 0.66 | 0.40 | 0.21 | 0.35 | 0.50 | 0.23 | 0.98 |
| current | 295.00 | 0.92 | 0.11 | 1.00 | 0.07 | 1.00 | 0.05 | 1.00 |
| goal_recog | 408.00 | 0.93 | 0.07 | 0.25 | 0.08 | 0.54 | 0.12 | 1.00 |
| insight_generic | 408.00 | 0.95 | 0.05 | 0.17 | 0.03 | 0.38 | 0.06 | 1.00 |
| insight_global | 408.00 | 0.95 | 0.05 | 0.17 | 0.03 | 0.38 | 0.07 | 1.00 |
| predicate_relax | 295.00 | 0.88 | 0.14 | 0.21 | 0.10 | 0.45 | 0.06 | 1.00 |
| random | 408.00 | 0.98 | 0.02 | 0.79 | 0.01 | 0.79 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.55 | 0.35 |
| current | 0.05 | 0.01 | 0.95 |
| goal_recog | 0.05 | 0.42 | 0.52 |
| insight_generic | 0.01 | 0.48 | 0.50 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.02 | 0.14 | 0.84 |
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
    GP   NaN       161    0.379       0.27

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

