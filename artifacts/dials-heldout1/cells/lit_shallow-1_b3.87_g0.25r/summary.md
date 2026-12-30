# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=101 sessions; best trajectory attention_belief 0.39 vs best reference insight_global 0.11 (gap +0.28, p=8.76e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.05 |
| goal_recog | 0.22 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.11 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.06 |
| goal_recog | 0.30 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.15 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.34 |
| goal_recog | 0.38 |
| insight_generic | 0.31 |
| insight_global | 0.36 |
| predicate_relax | 0.40 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.51 | 0.53 | 0.48 | 0.48 | 0.50 |
| ('GP', 'current') | 0.04 | 0.07 | 0.06 | 0.07 | 0.06 |
| ('GP', 'goal_recog') | 0.34 | 0.35 | 0.34 | 0.31 | 0.30 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.11 | 0.14 | 0.14 | 0.14 | 0.15 |
| ('GP', 'random') | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 527.00 | 0.57 | 0.46 | 0.23 | 0.43 | 0.46 | 0.37 | 0.99 |
| current | 548.00 | 0.96 | 0.01 | 1.00 | 0.07 | 1.00 | 0.07 | 1.00 |
| goal_recog | 677.00 | 0.88 | 0.03 | 0.35 | 0.09 | 0.72 | 0.20 | 1.00 |
| insight_generic | 677.00 | 0.97 | 0.00 | 0.19 | 0.05 | 0.48 | 0.04 | 1.00 |
| insight_global | 677.00 | 0.95 | 0.01 | 0.19 | 0.08 | 0.48 | 0.07 | 1.00 |
| predicate_relax | 548.00 | 0.82 | 0.17 | 0.21 | 0.15 | 0.47 | 0.11 | 1.00 |
| random | 677.00 | 0.98 | 0.01 | 0.79 | 0.03 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.42 | 0.39 |
| current | 0.07 | 0.03 | 0.91 |
| goal_recog | 0.09 | 0.38 | 0.53 |
| insight_generic | 0.01 | 0.30 | 0.69 |
| insight_global | 0.01 | 0.61 | 0.38 |
| predicate_relax | 0.06 | 0.12 | 0.83 |
| random | 0.00 | 0.05 | 0.94 |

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
    GP   NaN       321    0.517      0.436

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

