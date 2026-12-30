# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=25 sessions; best trajectory attention_belief 0.94 vs best reference current 0.15 (gap +0.79, p=1.81e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.84 |
| current | 0.08 |
| goal_recog | 0.44 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.15 |
| goal_recog | 0.37 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.04 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.55 |
| goal_recog | 0.52 |
| insight_generic | 0.23 |
| insight_global | 0.26 |
| predicate_relax | 0.51 |
| random | 0.47 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 0.96 | 0.93 | 0.93 | 1.00 |
| ('GP', 'current') | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 |
| ('GP', 'goal_recog') | 0.37 | 0.41 | 0.41 | 0.44 | 0.37 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.11 | 0.11 | 0.11 | 0.11 | 0.04 |
| ('GP', 'random') | 0.00 | 0.04 | 0.04 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 133.00 | 0.07 | 0.94 | 0.32 | 0.92 | 0.58 | 0.93 | 0.95 |
| current | 133.00 | 0.88 | 0.21 | 1.00 | 0.11 | 1.00 | 0.18 | 1.00 |
| goal_recog | 133.00 | 0.67 | 0.30 | 0.26 | 0.32 | 0.58 | 0.37 | 0.97 |
| insight_generic | 133.00 | 0.99 | 0.00 | 0.29 | 0.00 | 0.49 | 0.02 | 1.00 |
| insight_global | 133.00 | 0.99 | 0.00 | 0.29 | 0.00 | 0.49 | 0.02 | 1.00 |
| predicate_relax | 133.00 | 0.89 | 0.09 | 0.30 | 0.12 | 0.47 | 0.14 | 1.00 |
| random | 133.00 | 0.99 | 0.00 | 0.80 | 0.01 | 0.80 | 0.04 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.33 | 0.24 | 0.43 |
| current | 0.18 | 0.00 | 0.82 |
| goal_recog | 0.13 | 0.27 | 0.60 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.01 | 0.82 | 0.18 |
| predicate_relax | 0.04 | 0.07 | 0.89 |
| random | 0.01 | 0.06 | 0.93 |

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
    GP   NaN       294    0.136      0.358

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

