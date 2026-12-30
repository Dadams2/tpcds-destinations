# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory attention_belief 0.43 vs best reference current 0.02 (gap +0.41, p=0.0625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.14 |
| goal_recog | 0.43 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.88 |
| current | 0.19 |
| goal_recog | 0.69 |
| insight_generic | 0.12 |
| insight_global | 0.25 |
| predicate_relax | 0.12 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.49 |
| goal_recog | 0.40 |
| insight_generic | 0.10 |
| insight_global | 0.30 |
| predicate_relax | 0.37 |
| random | 0.39 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.62 | 0.69 | 0.69 | 0.75 | 0.88 |
| ('GP', 'current') | 0.12 | 0.12 | 0.12 | 0.12 | 0.19 |
| ('GP', 'goal_recog') | 0.69 | 0.69 | 0.69 | 0.69 | 0.69 |
| ('GP', 'insight_generic') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'insight_global') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'predicate_relax') | 0.19 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 15.00 | 0.50 | 0.50 | 0.48 | 0.38 | 0.64 | 0.53 | 0.93 |
| current | 22.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.04 | 1.00 |
| goal_recog | 26.00 | 0.63 | 0.33 | 0.74 | 0.23 | 0.86 | 0.42 | 0.98 |
| insight_generic | 26.00 | 1.00 | 0.00 | 0.42 | 0.00 | 0.71 | 0.00 | 1.00 |
| insight_global | 26.00 | 1.00 | 0.00 | 0.42 | 0.00 | 0.71 | 0.00 | 1.00 |
| predicate_relax | 22.00 | 0.99 | 0.00 | 0.03 | 0.00 | 0.94 | 0.04 | 1.00 |
| random | 26.00 | 1.00 | 0.00 | 0.68 | 0.00 | 0.68 | 0.00 | 0.96 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.39 | 0.28 | 0.33 |
| current | 0.04 | 0.04 | 0.91 |
| goal_recog | 0.31 | 0.25 | 0.44 |
| insight_generic | 0.00 | 0.28 | 0.72 |
| insight_global | 0.00 | 0.86 | 0.14 |
| predicate_relax | 0.01 | 0.09 | 0.90 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       294    0.255      0.299

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

