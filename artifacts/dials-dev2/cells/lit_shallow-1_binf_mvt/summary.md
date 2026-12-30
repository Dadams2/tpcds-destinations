# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=71 sessions; best trajectory attention_belief 0.35 vs best reference insight_global 0.10 (gap +0.25, p=7.99e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.08 |
| goal_recog | 0.30 |
| insight_generic | 0.07 |
| insight_global | 0.10 |
| predicate_relax | 0.21 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.16 |
| goal_recog | 0.51 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.43 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.33 |
| goal_recog | 0.45 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.40 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.35 | 0.49 | 0.57 | 0.55 | 0.79 |
| ('GP', 'current') | 0.09 | 0.13 | 0.15 | 0.12 | 0.16 |
| ('GP', 'goal_recog') | 0.34 | 0.38 | 0.49 | 0.43 | 0.51 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.21 | 0.24 | 0.22 | 0.26 | 0.43 |
| ('GP', 'random') | 0.01 | 0.06 | 0.04 | 0.05 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 313.00 | 0.38 | 0.70 | 0.16 | 0.58 | 0.37 | 0.44 | 1.00 |
| current | 315.00 | 0.91 | 0.13 | 1.00 | 0.09 | 1.00 | 0.08 | 1.00 |
| goal_recog | 382.00 | 0.62 | 0.34 | 0.57 | 0.36 | 0.81 | 0.32 | 1.00 |
| insight_generic | 382.00 | 0.91 | 0.07 | 0.37 | 0.09 | 0.52 | 0.09 | 1.00 |
| insight_global | 382.00 | 0.88 | 0.07 | 0.37 | 0.16 | 0.52 | 0.15 | 1.00 |
| predicate_relax | 315.00 | 0.58 | 0.43 | 0.29 | 0.38 | 0.89 | 0.23 | 1.00 |
| random | 382.00 | 0.97 | 0.05 | 0.81 | 0.03 | 0.81 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.32 | 0.51 |
| current | 0.08 | 0.00 | 0.91 |
| goal_recog | 0.16 | 0.30 | 0.54 |
| insight_generic | 0.02 | 0.43 | 0.55 |
| insight_global | 0.03 | 0.83 | 0.14 |
| predicate_relax | 0.16 | 0.05 | 0.79 |
| random | 0.01 | 0.04 | 0.96 |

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
    GP   NaN       161    0.646      0.604

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

