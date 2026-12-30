# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=62 sessions; best trajectory attention_belief 0.54 vs best reference current 0.09 (gap +0.45, p=1.6e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.06 |
| goal_recog | 0.29 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.24 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.14 |
| goal_recog | 0.40 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.42 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.39 |
| goal_recog | 0.53 |
| insight_generic | 0.30 |
| insight_global | 0.31 |
| predicate_relax | 0.45 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.82 | 0.59 | 0.53 | 0.59 | 0.70 |
| ('GP', 'current') | 0.20 | 0.10 | 0.14 | 0.12 | 0.14 |
| ('GP', 'goal_recog') | 0.77 | 0.44 | 0.45 | 0.38 | 0.41 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.38 | 0.32 | 0.29 | 0.29 | 0.40 |
| ('GP', 'random') | 0.06 | 0.04 | 0.03 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 580.00 | 0.20 | 0.93 | 0.11 | 0.82 | 0.26 | 0.59 | 1.00 |
| current | 601.00 | 0.89 | 0.14 | 1.00 | 0.10 | 1.00 | 0.09 | 1.00 |
| goal_recog | 746.00 | 0.58 | 0.46 | 0.43 | 0.35 | 0.72 | 0.34 | 1.00 |
| insight_generic | 746.00 | 0.97 | 0.03 | 0.31 | 0.03 | 0.52 | 0.03 | 1.00 |
| insight_global | 746.00 | 0.93 | 0.03 | 0.31 | 0.10 | 0.52 | 0.06 | 1.00 |
| predicate_relax | 601.00 | 0.52 | 0.60 | 0.12 | 0.43 | 0.36 | 0.32 | 1.00 |
| random | 746.00 | 0.96 | 0.04 | 0.77 | 0.04 | 0.77 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.32 | 0.41 |
| current | 0.09 | 0.02 | 0.89 |
| goal_recog | 0.17 | 0.30 | 0.53 |
| insight_generic | 0.01 | 0.41 | 0.59 |
| insight_global | 0.01 | 0.84 | 0.14 |
| predicate_relax | 0.20 | 0.06 | 0.74 |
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
    GP   NaN       161    0.553      0.532

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

