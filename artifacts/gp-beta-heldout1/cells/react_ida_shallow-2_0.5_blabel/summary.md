# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory attention_belief 0.06 vs best reference current 0.00 (gap +0.06, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.12 |
| current | 0.12 |
| goal_recog | 0.35 |
| insight_generic | 0.15 |
| insight_global | 0.10 |
| predicate_relax | 0.12 |
| random | 0.17 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 7.00 | 0.63 | 0.50 | 0.30 | 0.25 | 0.70 | 0.14 | 0.93 |
| current | 7.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 21.00 | 1.00 | 0.00 | 0.66 | 0.00 | 0.73 | 0.00 | 0.91 |
| insight_generic | 21.00 | 1.00 | 0.00 | 0.29 | 0.00 | 0.77 | 0.00 | 0.77 |
| insight_global | 21.00 | 1.00 | 0.00 | 0.29 | 0.00 | 0.77 | 0.00 | 0.77 |
| predicate_relax | 7.00 | 1.00 | 0.00 | 0.77 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 21.00 | 1.00 | 0.00 | 0.97 | 0.00 | 0.97 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.03 | 0.26 | 0.71 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.00 | 0.29 | 0.71 |
| insight_generic | 0.00 | 0.40 | 0.60 |
| insight_global | 0.00 | 0.83 | 0.17 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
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
    GP   NaN       294    0.014      0.414

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

