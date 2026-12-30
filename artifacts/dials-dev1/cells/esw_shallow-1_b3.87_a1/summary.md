# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=71 sessions; best trajectory goal_recog 0.66 vs best reference current 0.20 (gap +0.46, p=2.57e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.23 |
| goal_recog | 0.62 |
| insight_generic | 0.00 |
| insight_global | 0.04 |
| predicate_relax | 0.25 |
| random | 0.07 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.16 |
| goal_recog | 0.69 |
| insight_generic | 0.02 |
| insight_global | 0.08 |
| predicate_relax | 0.19 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.52 |
| goal_recog | 0.54 |
| insight_generic | 0.24 |
| insight_global | 0.28 |
| predicate_relax | 0.52 |
| random | 0.41 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.78 | 0.71 | 0.68 | 0.68 | 0.67 |
| ('GP', 'current') | 0.14 | 0.17 | 0.15 | 0.17 | 0.18 |
| ('GP', 'goal_recog') | 0.78 | 0.75 | 0.71 | 0.69 | 0.69 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.30 | 0.25 | 0.25 | 0.26 | 0.20 |
| ('GP', 'random') | 0.01 | 0.03 | 0.04 | 0.06 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 548.00 | 0.47 | 0.60 | 0.32 | 0.53 | 0.57 | 0.32 | 0.99 |
| current | 571.00 | 0.84 | 0.16 | 1.00 | 0.12 | 1.00 | 0.12 | 1.00 |
| goal_recog | 716.00 | 0.95 | 0.00 | 0.07 | 0.04 | 0.24 | 0.23 | 1.00 |
| insight_generic | 716.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.50 | 0.00 | 1.00 |
| insight_global | 716.00 | 1.00 | 0.00 | 0.22 | 0.01 | 0.50 | 0.01 | 1.00 |
| predicate_relax | 571.00 | 0.57 | 0.37 | 0.80 | 0.48 | 0.80 | 0.43 | 1.00 |
| random | 716.00 | 0.97 | 0.02 | 0.83 | 0.03 | 0.83 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.72 | 0.14 |
| current | 0.12 | 0.53 | 0.34 |
| goal_recog | 0.12 | 0.82 | 0.07 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.00 | 0.83 | 0.17 |
| predicate_relax | 0.14 | 0.39 | 0.47 |
| random | 0.01 | 0.38 | 0.62 |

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
    GP   NaN       161    0.783      0.659

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

