# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=19 sessions; best trajectory attention_belief 0.19 vs best reference insight_generic 0.05 (gap +0.14, p=0.0249); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.11 |
| current | 0.00 |
| goal_recog | 0.05 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.08 |
| goal_recog | 0.24 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.16 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.25 |
| goal_recog | 0.29 |
| insight_generic | 0.24 |
| insight_global | 0.23 |
| predicate_relax | 0.28 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.52 | 0.48 | 0.40 | 0.32 | 0.32 |
| ('GP', 'current') | 0.08 | 0.16 | 0.08 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.48 | 0.36 | 0.32 | 0.28 | 0.24 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.16 | 0.20 | 0.12 | 0.16 | 0.16 |
| ('GP', 'random') | 0.00 | 0.04 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 92.00 | 0.74 | 0.26 | 0.26 | 0.22 | 0.42 | 0.25 | 1.00 |
| current | 92.00 | 0.97 | 0.04 | 1.00 | 0.04 | 1.00 | 0.02 | 1.00 |
| goal_recog | 133.00 | 0.95 | 0.03 | 0.41 | 0.03 | 0.67 | 0.14 | 1.00 |
| insight_generic | 133.00 | 0.96 | 0.00 | 0.30 | 0.11 | 0.38 | 0.05 | 0.82 |
| insight_global | 133.00 | 0.96 | 0.00 | 0.30 | 0.11 | 0.38 | 0.05 | 0.82 |
| predicate_relax | 92.00 | 0.90 | 0.04 | 0.39 | 0.09 | 1.00 | 0.05 | 1.00 |
| random | 133.00 | 0.98 | 0.03 | 0.79 | 0.01 | 0.79 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.46 | 0.43 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.05 | 0.33 | 0.61 |
| insight_generic | 0.01 | 0.47 | 0.52 |
| insight_global | 0.01 | 0.72 | 0.27 |
| predicate_relax | 0.03 | 0.12 | 0.84 |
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
    GP   NaN       161    0.255      0.277

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

