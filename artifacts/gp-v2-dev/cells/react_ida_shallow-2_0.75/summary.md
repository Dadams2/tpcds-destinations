# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.00 vs best reference current 0.00 (gap +0.00, p=1); signal FAIL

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
| current | 0.25 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.25 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.23 |
| goal_recog | 0.40 |
| insight_generic | 0.27 |
| insight_global | 0.23 |
| predicate_relax | 0.17 |
| random | 0.17 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'current') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'goal_recog') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 13.00 | 1.00 | 0.00 | 0.23 | 0.00 | 0.38 | 0.00 | 0.66 |
| current | 13.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 22.00 | 1.00 | 0.00 | 0.15 | 0.00 | 0.25 | 0.00 | 0.72 |
| insight_generic | 22.00 | 1.00 | 0.00 | 0.16 | 0.00 | 0.48 | 0.00 | 0.48 |
| insight_global | 22.00 | 1.00 | 0.00 | 0.16 | 0.00 | 0.48 | 0.00 | 0.48 |
| predicate_relax | 13.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.61 | 0.00 | 1.00 |
| random | 22.00 | 1.00 | 0.00 | 0.95 | 0.00 | 0.95 | 0.00 | 0.95 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.00 | 0.25 | 0.75 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.00 | 0.26 | 0.74 |
| insight_generic | 0.00 | 0.76 | 0.24 |
| insight_global | 0.00 | 0.76 | 0.24 |
| predicate_relax | 0.00 | 0.11 | 0.89 |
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
    GP   NaN       229    0.017      0.464

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

