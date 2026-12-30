# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=102 sessions; best trajectory attention_belief 0.76 vs best reference current 0.20 (gap +0.56, p=1.9e-14); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.21 |
| goal_recog | 0.75 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.37 |
| random | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.19 |
| goal_recog | 0.84 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.30 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| current | 0.52 |
| goal_recog | 0.62 |
| insight_generic | 0.26 |
| insight_global | 0.31 |
| predicate_relax | 0.62 |
| random | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.89 | 0.85 | 0.82 | 0.81 | 0.80 |
| ('GP', 'current') | 0.16 | 0.17 | 0.17 | 0.19 | 0.19 |
| ('GP', 'goal_recog') | 0.88 | 0.83 | 0.81 | 0.79 | 0.84 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.19 | 0.23 | 0.25 | 0.25 | 0.31 |
| ('GP', 'random') | 0.07 | 0.06 | 0.06 | 0.05 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 365.00 | 0.20 | 0.97 | 0.33 | 0.78 | 0.55 | 0.58 | 1.00 |
| current | 393.00 | 0.84 | 0.20 | 1.00 | 0.16 | 1.00 | 0.16 | 1.00 |
| goal_recog | 395.00 | 0.62 | 0.29 | 0.21 | 0.41 | 0.46 | 0.54 | 1.00 |
| insight_generic | 395.00 | 0.97 | 0.00 | 0.33 | 0.04 | 0.66 | 0.04 | 1.00 |
| insight_global | 395.00 | 0.95 | 0.03 | 0.33 | 0.06 | 0.66 | 0.05 | 1.00 |
| predicate_relax | 393.00 | 0.72 | 0.20 | 0.86 | 0.31 | 0.86 | 0.32 | 1.00 |
| random | 395.00 | 0.97 | 0.01 | 0.75 | 0.04 | 0.75 | 0.05 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.59 | 0.13 |
| current | 0.16 | 0.44 | 0.40 |
| goal_recog | 0.25 | 0.60 | 0.15 |
| insight_generic | 0.01 | 0.31 | 0.68 |
| insight_global | 0.01 | 0.63 | 0.36 |
| predicate_relax | 0.12 | 0.38 | 0.50 |
| random | 0.01 | 0.43 | 0.56 |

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
    GP   NaN       321     0.72      0.657

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

