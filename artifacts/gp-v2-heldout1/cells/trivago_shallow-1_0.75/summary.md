# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory attention_belief 0.50 vs best reference current 0.00 (gap +0.50, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.00 |
| goal_recog | 0.75 |
| insight_generic | 0.12 |
| insight_global | 0.25 |
| predicate_relax | 0.12 |
| random | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.90 |
| current | 0.65 |
| goal_recog | 0.70 |
| insight_generic | 0.35 |
| insight_global | 0.40 |
| predicate_relax | 0.65 |
| random | 0.75 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 |
| ('GP', 'insight_generic') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'insight_global') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'random') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 10.00 | 0.85 | 0.00 | 0.64 | 0.20 | 0.74 | 0.20 | 0.97 |
| current | 10.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 12.00 | 0.98 | 0.00 | 0.59 | 0.00 | 0.67 | 0.17 | 1.00 |
| insight_generic | 12.00 | 1.00 | 0.00 | 0.06 | 0.00 | 0.06 | 0.00 | 1.00 |
| insight_global | 12.00 | 1.00 | 0.00 | 0.06 | 0.00 | 0.06 | 0.00 | 1.00 |
| predicate_relax | 10.00 | 1.00 | 0.00 | 0.78 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 12.00 | 1.00 | 0.00 | 0.63 | 0.00 | 0.63 | 0.00 | 0.90 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.48 | 0.36 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.13 | 0.32 | 0.55 |
| insight_generic | 0.00 | 0.17 | 0.83 |
| insight_global | 0.00 | 0.33 | 0.67 |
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
    GP   NaN       450    0.049       0.11

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

