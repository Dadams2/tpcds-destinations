# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=15 sessions; best trajectory attention_belief 0.88 vs best reference current 0.18 (gap +0.70, p=0.000977); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.87 |
| current | 0.20 |
| goal_recog | 0.47 |
| insight_generic | 0.00 |
| insight_global | 0.07 |
| predicate_relax | 0.13 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.27 |
| goal_recog | 0.53 |
| insight_generic | 0.00 |
| insight_global | 0.07 |
| predicate_relax | 0.13 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.51 |
| goal_recog | 0.52 |
| insight_generic | 0.29 |
| insight_global | 0.26 |
| predicate_relax | 0.49 |
| random | 0.46 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.93 | 0.93 | 0.87 | 0.80 | 1.00 |
| ('GP', 'current') | 0.20 | 0.20 | 0.20 | 0.13 | 0.27 |
| ('GP', 'goal_recog') | 0.33 | 0.53 | 0.60 | 0.53 | 0.53 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.20 | 0.20 | 0.20 | 0.07 | 0.13 |
| ('GP', 'random') | 0.07 | 0.07 | 0.00 | 0.07 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 47.00 | 0.12 | 0.75 | 0.10 | 0.88 | 0.60 | 0.83 | 1.00 |
| current | 47.00 | 0.55 | 0.58 | 1.00 | 0.50 | 1.00 | 0.43 | 1.00 |
| goal_recog | 47.00 | 0.45 | 0.50 | 0.59 | 0.54 | 0.63 | 0.45 | 0.99 |
| insight_generic | 47.00 | 1.00 | 0.00 | 0.18 | 0.00 | 0.71 | 0.00 | 1.00 |
| insight_global | 47.00 | 0.97 | 0.00 | 0.18 | 0.08 | 0.71 | 0.04 | 1.00 |
| predicate_relax | 47.00 | 0.62 | 0.33 | 0.17 | 0.33 | 0.49 | 0.43 | 1.00 |
| random | 47.00 | 0.92 | 0.08 | 0.82 | 0.12 | 0.82 | 0.09 | 0.96 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.38 | 0.21 | 0.41 |
| current | 0.43 | 0.04 | 0.53 |
| goal_recog | 0.17 | 0.36 | 0.48 |
| insight_generic | 0.00 | 0.24 | 0.76 |
| insight_global | 0.01 | 0.78 | 0.21 |
| predicate_relax | 0.12 | 0.04 | 0.84 |
| random | 0.02 | 0.08 | 0.91 |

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
    GP   NaN       140    0.164        0.4

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

