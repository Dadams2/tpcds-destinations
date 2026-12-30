# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog 0.77 vs best reference random 0.08 (gap +0.69, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.00 |
| goal_recog | 0.75 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.25 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.00 |
| goal_recog | 0.40 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.50 |
| goal_recog | 0.55 |
| insight_generic | 0.12 |
| insight_global | 0.17 |
| predicate_relax | 0.55 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 0.60 | 0.60 | 0.40 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 0.80 | 0.60 | 0.40 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.20 | 0.20 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 16.00 | 0.15 | 0.75 | 0.19 | 0.88 | 0.22 | 0.94 | 0.55 |
| current | 16.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 22.00 | 0.25 | 0.83 | 0.68 | 0.55 | 0.83 | 0.77 | 0.91 |
| insight_generic | 22.00 | 1.00 | 0.00 | 0.40 | 0.00 | 0.40 | 0.00 | 0.40 |
| insight_global | 22.00 | 1.00 | 0.00 | 0.40 | 0.00 | 0.40 | 0.00 | 0.40 |
| predicate_relax | 16.00 | 0.64 | 0.50 | 1.00 | 0.25 | 1.00 | 0.12 | 1.00 |
| random | 22.00 | 1.00 | 0.00 | 0.83 | 0.00 | 0.83 | 0.04 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.23 | 0.55 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.26 | 0.19 | 0.56 |
| insight_generic | 0.00 | 0.60 | 0.40 |
| insight_global | 0.00 | 0.67 | 0.33 |
| predicate_relax | 0.08 | 0.00 | 0.92 |
| random | 0.01 | 0.00 | 0.99 |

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
    GP   NaN       313    0.073      0.288

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

