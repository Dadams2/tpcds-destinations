# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=60 sessions; best trajectory attention_belief 0.32 vs best reference current 0.08 (gap +0.24, p=3.55e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.07 |
| goal_recog | 0.20 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.18 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.10 |
| goal_recog | 0.35 |
| insight_generic | 0.04 |
| insight_global | 0.06 |
| predicate_relax | 0.30 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.34 |
| goal_recog | 0.40 |
| insight_generic | 0.27 |
| insight_global | 0.27 |
| predicate_relax | 0.40 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.45 | 0.54 | 0.48 | 0.41 | 0.52 |
| ('GP', 'current') | 0.13 | 0.13 | 0.12 | 0.09 | 0.10 |
| ('GP', 'goal_recog') | 0.41 | 0.36 | 0.42 | 0.33 | 0.35 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.23 | 0.29 | 0.14 | 0.17 | 0.30 |
| ('GP', 'random') | 0.03 | 0.07 | 0.03 | 0.01 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 329.00 | 0.44 | 0.67 | 0.22 | 0.52 | 0.39 | 0.35 | 1.00 |
| current | 330.00 | 0.94 | 0.07 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 433.00 | 0.82 | 0.15 | 0.44 | 0.22 | 0.76 | 0.23 | 1.00 |
| insight_generic | 433.00 | 0.96 | 0.06 | 0.17 | 0.03 | 0.38 | 0.05 | 1.00 |
| insight_global | 433.00 | 0.92 | 0.06 | 0.17 | 0.09 | 0.38 | 0.08 | 1.00 |
| predicate_relax | 330.00 | 0.67 | 0.37 | 0.21 | 0.30 | 0.52 | 0.20 | 1.00 |
| random | 433.00 | 0.98 | 0.03 | 0.79 | 0.02 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.40 | 0.43 |
| current | 0.06 | 0.02 | 0.92 |
| goal_recog | 0.13 | 0.36 | 0.50 |
| insight_generic | 0.01 | 0.51 | 0.48 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.14 | 0.14 | 0.72 |
| random | 0.00 | 0.04 | 0.95 |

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
    GP   NaN       161    0.528      0.418

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

