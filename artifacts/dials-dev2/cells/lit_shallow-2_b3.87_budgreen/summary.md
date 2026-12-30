# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=83 sessions; best trajectory goal_recog 0.31 vs best reference insight_global 0.07 (gap +0.24, p=8.48e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.04 |
| goal_recog | 0.37 |
| insight_generic | 0.02 |
| insight_global | 0.07 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| current | 0.09 |
| goal_recog | 0.61 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.18 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.40 |
| goal_recog | 0.56 |
| insight_generic | 0.23 |
| insight_global | 0.26 |
| predicate_relax | 0.43 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.27 | 0.31 | 0.30 | 0.38 | 0.60 |
| ('GP', 'current') | 0.06 | 0.05 | 0.04 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.28 | 0.34 | 0.39 | 0.46 | 0.59 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.08 | 0.06 | 0.09 | 0.13 | 0.19 |
| ('GP', 'random') | 0.01 | 0.00 | 0.02 | 0.02 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 351.00 | 0.41 | 0.62 | 0.14 | 0.57 | 0.34 | 0.42 | 0.99 |
| current | 351.00 | 0.93 | 0.07 | 1.00 | 0.09 | 1.00 | 0.08 | 1.00 |
| goal_recog | 653.00 | 0.57 | 0.50 | 0.51 | 0.37 | 0.77 | 0.31 | 1.00 |
| insight_generic | 653.00 | 0.99 | 0.00 | 0.28 | 0.00 | 0.58 | 0.04 | 1.00 |
| insight_global | 653.00 | 0.96 | 0.00 | 0.28 | 0.05 | 0.58 | 0.07 | 1.00 |
| predicate_relax | 351.00 | 0.80 | 0.20 | 0.33 | 0.18 | 0.57 | 0.17 | 1.00 |
| random | 653.00 | 1.00 | 0.00 | 0.83 | 0.00 | 0.83 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.31 | 0.50 |
| current | 0.08 | 0.04 | 0.88 |
| goal_recog | 0.14 | 0.39 | 0.46 |
| insight_generic | 0.01 | 0.45 | 0.55 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.08 | 0.09 | 0.83 |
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
    GP   NaN       161    0.602      0.662

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

