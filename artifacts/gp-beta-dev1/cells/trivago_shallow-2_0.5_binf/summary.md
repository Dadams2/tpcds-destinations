# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.17 vs best reference current 0.00 (gap +0.17, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.33 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.00 |
| goal_recog | 0.67 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.33 |
| goal_recog | 0.37 |
| insight_generic | 0.13 |
| insight_global | 0.07 |
| predicate_relax | 0.40 |
| random | 0.10 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.33 | 1.00 | 1.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.00 | 0.67 | 0.67 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.33 | 0.33 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 3.00 | 0.11 | 1.00 | 0.30 | 1.00 | 0.30 | 0.67 | 0.67 |
| current | 3.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 8.00 | 1.00 | 0.00 | 0.72 | 0.00 | 0.92 | 0.00 | 1.00 |
| insight_generic | 8.00 | 1.00 | 0.00 | 0.33 | 0.00 | 0.33 | 0.00 | 0.88 |
| insight_global | 8.00 | 1.00 | 0.00 | 0.33 | 0.00 | 0.33 | 0.00 | 0.88 |
| predicate_relax | 3.00 | 0.11 | 1.00 | 0.06 | 1.00 | 0.10 | 0.67 | 1.00 |
| random | 8.00 | 1.00 | 0.00 | 0.73 | 0.00 | 0.73 | 0.00 | 0.73 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.40 | 0.47 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.00 | 0.20 | 0.80 |
| insight_generic | 0.00 | 0.45 | 0.55 |
| insight_global | 0.00 | 0.85 | 0.15 |
| predicate_relax | 0.29 | 0.29 | 0.43 |
| random | 0.00 | 0.00 | 1.00 |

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
    GP   NaN       161    0.019      0.206

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

