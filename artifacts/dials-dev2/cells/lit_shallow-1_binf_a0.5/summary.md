# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=51 sessions; best trajectory attention_belief 0.56 vs best reference current 0.14 (gap +0.42, p=1.36e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.18 |
| goal_recog | 0.57 |
| insight_generic | 0.04 |
| insight_global | 0.10 |
| predicate_relax | 0.29 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.14 |
| goal_recog | 0.65 |
| insight_generic | 0.03 |
| insight_global | 0.08 |
| predicate_relax | 0.32 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.48 |
| goal_recog | 0.56 |
| insight_generic | 0.27 |
| insight_global | 0.31 |
| predicate_relax | 0.54 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.66 | 0.60 | 0.68 | 0.77 | 0.83 |
| ('GP', 'current') | 0.11 | 0.11 | 0.14 | 0.12 | 0.15 |
| ('GP', 'goal_recog') | 0.65 | 0.55 | 0.58 | 0.63 | 0.65 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.20 | 0.23 | 0.26 | 0.32 | 0.31 |
| ('GP', 'random') | 0.03 | 0.06 | 0.03 | 0.03 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 207.00 | 0.23 | 0.89 | 0.12 | 0.72 | 0.33 | 0.56 | 1.00 |
| current | 220.00 | 0.88 | 0.13 | 1.00 | 0.13 | 1.00 | 0.11 | 1.00 |
| goal_recog | 255.00 | 0.54 | 0.48 | 0.35 | 0.35 | 0.71 | 0.43 | 1.00 |
| insight_generic | 255.00 | 0.97 | 0.00 | 0.19 | 0.05 | 0.37 | 0.04 | 1.00 |
| insight_global | 255.00 | 0.95 | 0.00 | 0.19 | 0.09 | 0.37 | 0.07 | 1.00 |
| predicate_relax | 220.00 | 0.59 | 0.49 | 0.26 | 0.40 | 0.89 | 0.28 | 1.00 |
| random | 255.00 | 0.96 | 0.03 | 0.75 | 0.03 | 0.75 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.26 | 0.47 | 0.27 |
| current | 0.11 | 0.26 | 0.62 |
| goal_recog | 0.21 | 0.53 | 0.26 |
| insight_generic | 0.01 | 0.52 | 0.47 |
| insight_global | 0.01 | 0.88 | 0.11 |
| predicate_relax | 0.17 | 0.28 | 0.55 |
| random | 0.00 | 0.26 | 0.74 |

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
    GP   NaN       161    0.571      0.507

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

