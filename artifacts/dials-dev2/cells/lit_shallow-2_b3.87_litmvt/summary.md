# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=24 sessions; best trajectory goal_recog 0.30 vs best reference current 0.00 (gap +0.30, p=0.00391); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.11 |
| goal_recog | 0.66 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.13 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.40 |
| goal_recog | 0.57 |
| insight_generic | 0.20 |
| insight_global | 0.18 |
| predicate_relax | 0.38 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.42 | 0.42 | 0.47 | 0.60 | 0.68 |
| ('GP', 'current') | 0.08 | 0.08 | 0.08 | 0.10 | 0.10 |
| ('GP', 'goal_recog') | 0.42 | 0.42 | 0.55 | 0.60 | 0.66 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.08 | 0.13 | 0.13 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.03 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 21.00 | 0.20 | 1.00 | 0.03 | 0.90 | 0.39 | 0.52 | 0.90 |
| current | 21.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 51.00 | 0.49 | 0.69 | 0.41 | 0.50 | 0.58 | 0.28 | 0.99 |
| insight_generic | 51.00 | 1.00 | 0.00 | 0.50 | 0.00 | 0.69 | 0.00 | 1.00 |
| insight_global | 51.00 | 1.00 | 0.00 | 0.50 | 0.00 | 0.69 | 0.00 | 1.00 |
| predicate_relax | 21.00 | 1.00 | 0.00 | 0.39 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 51.00 | 1.00 | 0.00 | 0.92 | 0.00 | 0.92 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.25 | 0.31 | 0.44 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.14 | 0.34 | 0.52 |
| insight_generic | 0.00 | 0.36 | 0.64 |
| insight_global | 0.00 | 0.84 | 0.16 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       161    0.236      0.685

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

