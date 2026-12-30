# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=122 sessions; best trajectory attention_belief 0.42 vs best reference insight_global 0.14 (gap +0.28, p=2.31e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.07 |
| goal_recog | 0.27 |
| insight_generic | 0.08 |
| insight_global | 0.14 |
| predicate_relax | 0.16 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.09 |
| goal_recog | 0.47 |
| insight_generic | 0.07 |
| insight_global | 0.12 |
| predicate_relax | 0.22 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.38 |
| goal_recog | 0.39 |
| insight_generic | 0.29 |
| insight_global | 0.38 |
| predicate_relax | 0.44 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.51 | 0.55 | 0.55 | 0.80 |
| ('GP', 'current') | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.30 | 0.33 | 0.40 | 0.38 | 0.47 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.09 | 0.12 | 0.17 | 0.17 | 0.22 |
| ('GP', 'random') | 0.04 | 0.04 | 0.02 | 0.04 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 419.00 | 0.43 | 0.63 | 0.17 | 0.56 | 0.36 | 0.51 | 0.99 |
| current | 422.00 | 0.89 | 0.18 | 1.00 | 0.10 | 1.00 | 0.11 | 1.00 |
| goal_recog | 514.00 | 0.69 | 0.25 | 0.63 | 0.30 | 0.85 | 0.28 | 1.00 |
| insight_generic | 514.00 | 0.93 | 0.05 | 0.41 | 0.09 | 0.49 | 0.08 | 1.00 |
| insight_global | 514.00 | 0.92 | 0.05 | 0.41 | 0.09 | 0.49 | 0.14 | 1.00 |
| predicate_relax | 422.00 | 0.74 | 0.28 | 0.19 | 0.20 | 0.55 | 0.16 | 1.00 |
| random | 514.00 | 0.97 | 0.02 | 0.79 | 0.02 | 0.79 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.37 | 0.39 |
| current | 0.11 | 0.02 | 0.87 |
| goal_recog | 0.13 | 0.34 | 0.53 |
| insight_generic | 0.02 | 0.30 | 0.68 |
| insight_global | 0.03 | 0.60 | 0.37 |
| predicate_relax | 0.09 | 0.06 | 0.86 |
| random | 0.01 | 0.04 | 0.95 |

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
    GP   NaN       321    0.589      0.598

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

