# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=12 sessions; best trajectory attention_belief 0.31 vs best reference insight_global 0.17 (gap +0.14, p=0.275); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.00 |
| goal_recog | 0.08 |
| insight_generic | 0.00 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.00 |
| goal_recog | 0.12 |
| insight_generic | 0.00 |
| insight_global | 0.12 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.23 |
| goal_recog | 0.21 |
| insight_generic | 0.23 |
| insight_global | 0.33 |
| predicate_relax | 0.22 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.56 | 0.38 | 0.31 | 0.25 |
| ('GP', 'current') | 0.00 | 0.06 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.19 | 0.19 | 0.06 | 0.06 | 0.12 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.00 | 0.06 | 0.06 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 81.00 | 0.63 | 0.50 | 0.24 | 0.42 | 0.28 | 0.27 | 0.99 |
| current | 81.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.01 | 1.00 |
| goal_recog | 110.00 | 1.00 | 0.00 | 0.39 | 0.00 | 0.67 | 0.03 | 0.99 |
| insight_generic | 110.00 | 1.00 | 0.00 | 0.52 | 0.00 | 0.82 | 0.00 | 1.00 |
| insight_global | 110.00 | 0.92 | 0.00 | 0.52 | 0.00 | 0.82 | 0.19 | 1.00 |
| predicate_relax | 81.00 | 0.95 | 0.05 | 0.19 | 0.03 | 0.46 | 0.04 | 1.00 |
| random | 110.00 | 1.00 | 0.00 | 0.79 | 0.00 | 0.79 | 0.01 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.43 | 0.46 |
| current | 0.01 | 0.03 | 0.96 |
| goal_recog | 0.01 | 0.39 | 0.60 |
| insight_generic | 0.00 | 0.35 | 0.65 |
| insight_global | 0.09 | 0.84 | 0.08 |
| predicate_relax | 0.02 | 0.07 | 0.91 |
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
    GP   NaN       161     0.18      0.231

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

