# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=49 sessions; best trajectory attention_belief 1.00 vs best reference current 0.22 (gap +0.77, p=1.12e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.98 |
| current | 0.22 |
| goal_recog | 0.69 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.35 |
| random | 0.06 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.18 |
| goal_recog | 0.64 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.28 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.84 |
| current | 0.61 |
| goal_recog | 0.66 |
| insight_generic | 0.29 |
| insight_global | 0.30 |
| predicate_relax | 0.68 |
| random | 0.45 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 0.98 | 1.00 |
| ('GP', 'current') | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 |
| ('GP', 'goal_recog') | 0.54 | 0.57 | 0.62 | 0.61 | 0.64 |
| ('GP', 'insight_generic') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.31 | 0.31 | 0.29 | 0.26 | 0.28 |
| ('GP', 'random') | 0.05 | 0.03 | 0.05 | 0.03 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 179.00 | 0.00 | 1.00 | 0.29 | 1.00 | 0.40 | 0.99 | 0.99 |
| current | 179.00 | 0.70 | 0.33 | 1.00 | 0.30 | 1.00 | 0.23 | 1.00 |
| goal_recog | 179.00 | 0.24 | 0.87 | 0.49 | 0.74 | 0.70 | 0.70 | 0.98 |
| insight_generic | 179.00 | 0.95 | 0.00 | 0.29 | 0.07 | 0.57 | 0.06 | 1.00 |
| insight_global | 179.00 | 0.93 | 0.00 | 0.29 | 0.07 | 0.57 | 0.12 | 1.00 |
| predicate_relax | 179.00 | 0.46 | 0.60 | 0.17 | 0.43 | 0.40 | 0.38 | 1.00 |
| random | 179.00 | 0.88 | 0.16 | 0.80 | 0.10 | 0.80 | 0.06 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.52 | 0.19 | 0.29 |
| current | 0.23 | 0.00 | 0.77 |
| goal_recog | 0.40 | 0.13 | 0.47 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.02 | 0.79 | 0.19 |
| predicate_relax | 0.24 | 0.01 | 0.75 |
| random | 0.01 | 0.05 | 0.94 |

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
    GP   NaN       294    0.296      0.806

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

