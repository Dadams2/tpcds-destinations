# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=37 sessions; best trajectory attention_belief 0.26 vs best reference current 0.06 (gap +0.20, p=8.75e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.08 |
| goal_recog | 0.19 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.09 |
| goal_recog | 0.37 |
| insight_generic | 0.02 |
| insight_global | 0.04 |
| predicate_relax | 0.22 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.32 |
| goal_recog | 0.37 |
| insight_generic | 0.25 |
| insight_global | 0.26 |
| predicate_relax | 0.37 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.52 | 0.43 | 0.46 | 0.41 | 0.50 |
| ('GP', 'current') | 0.15 | 0.11 | 0.11 | 0.09 | 0.11 |
| ('GP', 'goal_recog') | 0.46 | 0.39 | 0.41 | 0.35 | 0.37 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.22 | 0.22 | 0.11 | 0.13 | 0.17 |
| ('GP', 'random') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 193.00 | 0.56 | 0.48 | 0.23 | 0.42 | 0.35 | 0.31 | 1.00 |
| current | 193.00 | 0.96 | 0.04 | 1.00 | 0.05 | 1.00 | 0.06 | 1.00 |
| goal_recog | 288.00 | 0.94 | 0.00 | 0.38 | 0.06 | 0.67 | 0.15 | 1.00 |
| insight_generic | 288.00 | 0.98 | 0.00 | 0.38 | 0.04 | 0.72 | 0.02 | 1.00 |
| insight_global | 288.00 | 0.96 | 0.00 | 0.38 | 0.04 | 0.72 | 0.08 | 1.00 |
| predicate_relax | 193.00 | 0.77 | 0.21 | 0.28 | 0.22 | 0.52 | 0.14 | 1.00 |
| random | 288.00 | 0.99 | 0.01 | 0.79 | 0.01 | 0.79 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.34 | 0.50 |
| current | 0.06 | 0.03 | 0.92 |
| goal_recog | 0.09 | 0.35 | 0.56 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.04 | 0.81 | 0.15 |
| predicate_relax | 0.09 | 0.10 | 0.81 |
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
    GP   NaN       161    0.385      0.362

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

