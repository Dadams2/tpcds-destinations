# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory attention_belief 0.16 vs best reference current 0.06 (gap +0.09, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.25 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.25 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.25 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.85 |
| goal_recog | 0.33 |
| insight_generic | 0.38 |
| insight_global | 0.45 |
| predicate_relax | 0.85 |
| random | 0.62 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.00 | 0.50 | 0.50 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.25 | 0.25 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.00 | 0.25 | 0.25 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.25 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 17.00 | 0.75 | 0.25 | 0.25 | 0.12 | 0.30 | 0.23 | 0.98 |
| current | 17.00 | 0.80 | 0.25 | 1.00 | 0.12 | 1.00 | 0.06 | 1.00 |
| goal_recog | 26.00 | 0.98 | 0.00 | 0.40 | 0.00 | 0.58 | 0.04 | 0.99 |
| insight_generic | 26.00 | 1.00 | 0.00 | 0.14 | 0.00 | 0.14 | 0.00 | 0.75 |
| insight_global | 26.00 | 1.00 | 0.00 | 0.14 | 0.00 | 0.14 | 0.00 | 0.75 |
| predicate_relax | 17.00 | 0.94 | 0.00 | 0.10 | 0.12 | 1.00 | 0.06 | 1.00 |
| random | 26.00 | 1.00 | 0.00 | 0.73 | 0.00 | 0.73 | 0.00 | 0.92 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.53 | 0.38 |
| current | 0.06 | 0.00 | 0.94 |
| goal_recog | 0.02 | 0.18 | 0.80 |
| insight_generic | 0.00 | 0.54 | 0.46 |
| insight_global | 0.00 | 0.81 | 0.18 |
| predicate_relax | 0.03 | 0.00 | 0.97 |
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
    GP   NaN       161    0.025      0.211

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

