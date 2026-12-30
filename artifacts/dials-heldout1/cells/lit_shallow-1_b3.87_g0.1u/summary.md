# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=100 sessions; best trajectory attention_belief 0.41 vs best reference insight_global 0.14 (gap +0.27, p=2.15e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.08 |
| goal_recog | 0.27 |
| insight_generic | 0.07 |
| insight_global | 0.14 |
| predicate_relax | 0.16 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.09 |
| goal_recog | 0.45 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.20 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.35 |
| goal_recog | 0.38 |
| insight_generic | 0.29 |
| insight_global | 0.38 |
| predicate_relax | 0.39 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.55 | 0.53 | 0.53 | 0.53 | 0.68 |
| ('GP', 'current') | 0.08 | 0.10 | 0.07 | 0.09 | 0.10 |
| ('GP', 'goal_recog') | 0.38 | 0.38 | 0.43 | 0.39 | 0.45 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.14 | 0.17 | 0.20 |
| ('GP', 'random') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 489.00 | 0.48 | 0.56 | 0.20 | 0.48 | 0.49 | 0.42 | 0.99 |
| current | 496.00 | 0.88 | 0.18 | 1.00 | 0.14 | 1.00 | 0.10 | 1.00 |
| goal_recog | 620.00 | 0.79 | 0.19 | 0.45 | 0.23 | 0.76 | 0.25 | 1.00 |
| insight_generic | 620.00 | 0.97 | 0.00 | 0.29 | 0.05 | 0.48 | 0.04 | 1.00 |
| insight_global | 620.00 | 0.94 | 0.07 | 0.29 | 0.09 | 0.48 | 0.10 | 1.00 |
| predicate_relax | 496.00 | 0.80 | 0.23 | 0.20 | 0.17 | 0.43 | 0.12 | 1.00 |
| random | 620.00 | 0.98 | 0.01 | 0.79 | 0.03 | 0.79 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.40 | 0.38 |
| current | 0.10 | 0.03 | 0.87 |
| goal_recog | 0.12 | 0.39 | 0.49 |
| insight_generic | 0.01 | 0.33 | 0.66 |
| insight_global | 0.02 | 0.63 | 0.34 |
| predicate_relax | 0.06 | 0.09 | 0.84 |
| random | 0.01 | 0.06 | 0.94 |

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
    GP   NaN       321     0.52      0.495

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

