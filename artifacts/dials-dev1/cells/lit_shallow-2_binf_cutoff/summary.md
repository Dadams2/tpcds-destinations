# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=63 sessions; best trajectory goal_recog 0.33 vs best reference insight_global 0.06 (gap +0.26, p=3.27e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.02 |
| goal_recog | 0.38 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.16 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.03 |
| goal_recog | 0.49 |
| insight_generic | 0.04 |
| insight_global | 0.06 |
| predicate_relax | 0.29 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.42 |
| goal_recog | 0.55 |
| insight_generic | 0.24 |
| insight_global | 0.27 |
| predicate_relax | 0.45 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.12 | 0.22 | 0.27 | 0.27 | 0.56 |
| ('GP', 'current') | 0.00 | 0.00 | 0.04 | 0.01 | 0.03 |
| ('GP', 'goal_recog') | 0.21 | 0.34 | 0.41 | 0.38 | 0.46 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.00 | 0.09 | 0.16 | 0.16 | 0.28 |
| ('GP', 'random') | 0.01 | 0.00 | 0.03 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 456.00 | 0.41 | 0.71 | 0.14 | 0.64 | 0.37 | 0.42 | 0.99 |
| current | 497.00 | 0.99 | 0.00 | 1.00 | 0.01 | 1.00 | 0.01 | 1.00 |
| goal_recog | 767.00 | 0.55 | 0.55 | 0.13 | 0.47 | 0.46 | 0.39 | 1.00 |
| insight_generic | 767.00 | 0.94 | 0.00 | 0.25 | 0.12 | 0.58 | 0.07 | 1.00 |
| insight_global | 767.00 | 0.91 | 0.00 | 0.25 | 0.19 | 0.58 | 0.11 | 1.00 |
| predicate_relax | 497.00 | 0.73 | 0.25 | 0.17 | 0.27 | 0.46 | 0.16 | 1.00 |
| random | 767.00 | 0.98 | 0.02 | 0.90 | 0.01 | 0.90 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.34 | 0.49 |
| current | 0.01 | 0.04 | 0.95 |
| goal_recog | 0.16 | 0.26 | 0.57 |
| insight_generic | 0.01 | 0.40 | 0.59 |
| insight_global | 0.02 | 0.82 | 0.15 |
| predicate_relax | 0.11 | 0.11 | 0.79 |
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
    GP   NaN       161    0.422      0.849

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

