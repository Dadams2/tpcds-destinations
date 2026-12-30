# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory attention_belief 0.97 vs best reference current 0.20 (gap +0.77, p=0.125); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.20 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.40 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.22 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.33 |
| random | 0.11 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.52 |
| goal_recog | 0.68 |
| insight_generic | 0.20 |
| insight_global | 0.14 |
| predicate_relax | 0.58 |
| random | 0.56 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 0.89 | 1.00 |
| ('GP', 'current') | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 1.00 | 0.89 | 1.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.22 | 0.22 | 0.22 | 0.22 | 0.33 |
| ('GP', 'random') | 0.00 | 0.00 | 0.11 | 0.11 | 0.11 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 11.00 | 0.01 | 1.00 | 0.29 | 1.00 | 0.54 | 0.91 | 0.97 |
| current | 11.00 | 0.86 | 0.33 | 1.00 | 0.17 | 1.00 | 0.09 | 1.00 |
| goal_recog | 11.00 | 0.28 | 0.67 | 0.61 | 0.83 | 0.68 | 0.91 | 0.94 |
| insight_generic | 11.00 | 1.00 | 0.00 | 0.80 | 0.00 | 0.80 | 0.00 | 1.00 |
| insight_global | 11.00 | 1.00 | 0.00 | 0.80 | 0.00 | 0.80 | 0.00 | 1.00 |
| predicate_relax | 11.00 | 0.62 | 0.33 | 1.00 | 0.33 | 1.00 | 0.18 | 1.00 |
| random | 11.00 | 1.00 | 0.00 | 0.86 | 0.00 | 0.86 | 0.00 | 0.97 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.18 | 0.58 |
| current | 0.09 | 0.00 | 0.91 |
| goal_recog | 0.24 | 0.18 | 0.58 |
| insight_generic | 0.00 | 0.40 | 0.60 |
| insight_global | 0.00 | 0.58 | 0.42 |
| predicate_relax | 0.17 | 0.00 | 0.83 |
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
    GP   NaN       229    0.066      0.305

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

