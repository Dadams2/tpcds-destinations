# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.16 vs best reference current 0.02 (gap +0.15, p=0.125); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.09 |
| current | 0.09 |
| goal_recog | 0.18 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.09 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.08 |
| goal_recog | 0.17 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.17 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.33 |
| goal_recog | 0.35 |
| insight_generic | 0.19 |
| insight_global | 0.21 |
| predicate_relax | 0.32 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.25 | 0.33 | 0.17 | 0.17 |
| ('GP', 'current') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.08 | 0.25 | 0.33 | 0.17 | 0.17 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.17 | 0.17 | 0.17 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 60.00 | 0.71 | 0.40 | 0.11 | 0.37 | 0.32 | 0.25 | 0.87 |
| current | 60.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.03 | 1.00 |
| goal_recog | 97.00 | 0.74 | 0.17 | 0.35 | 0.19 | 0.50 | 0.15 | 0.98 |
| insight_generic | 97.00 | 1.00 | 0.00 | 0.60 | 0.00 | 0.68 | 0.00 | 1.00 |
| insight_global | 97.00 | 1.00 | 0.00 | 0.60 | 0.00 | 0.68 | 0.00 | 1.00 |
| predicate_relax | 60.00 | 0.82 | 0.27 | 1.00 | 0.13 | 1.00 | 0.07 | 1.00 |
| random | 97.00 | 1.00 | 0.00 | 0.94 | 0.00 | 0.94 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.28 | 0.54 |
| current | 0.03 | 0.00 | 0.97 |
| goal_recog | 0.11 | 0.25 | 0.64 |
| insight_generic | 0.00 | 0.41 | 0.59 |
| insight_global | 0.00 | 0.79 | 0.21 |
| predicate_relax | 0.07 | 0.05 | 0.88 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       290    0.041      0.388

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

