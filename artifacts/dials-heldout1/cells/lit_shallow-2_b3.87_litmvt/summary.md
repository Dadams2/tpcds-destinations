# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=36 sessions; best trajectory goal_recog 0.17 vs best reference insight_generic 0.08 (gap +0.09, p=0.129); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| current | 0.06 |
| goal_recog | 0.19 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.06 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.19 |
| goal_recog | 0.55 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.15 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.39 |
| goal_recog | 0.54 |
| insight_generic | 0.32 |
| insight_global | 0.43 |
| predicate_relax | 0.39 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.19 | 0.19 | 0.47 | 0.45 | 0.60 |
| ('GP', 'current') | 0.09 | 0.09 | 0.17 | 0.17 | 0.19 |
| ('GP', 'goal_recog') | 0.21 | 0.23 | 0.47 | 0.45 | 0.55 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.09 | 0.09 | 0.19 | 0.15 | 0.15 |
| ('GP', 'random') | 0.04 | 0.04 | 0.04 | 0.09 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 27.00 | 0.42 | 0.71 | 0.17 | 0.71 | 0.30 | 0.41 | 0.97 |
| current | 27.00 | 0.74 | 0.14 | 1.00 | 0.21 | 1.00 | 0.15 | 1.00 |
| goal_recog | 79.00 | 0.69 | 0.30 | 0.42 | 0.30 | 0.62 | 0.20 | 0.99 |
| insight_generic | 79.00 | 0.94 | 0.05 | 0.41 | 0.07 | 0.61 | 0.09 | 1.00 |
| insight_global | 79.00 | 0.94 | 0.05 | 0.41 | 0.07 | 0.61 | 0.09 | 1.00 |
| predicate_relax | 27.00 | 0.51 | 0.57 | 0.33 | 0.36 | 1.00 | 0.26 | 1.00 |
| random | 79.00 | 0.98 | 0.00 | 0.92 | 0.03 | 0.92 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.38 | 0.41 |
| current | 0.15 | 0.00 | 0.85 |
| goal_recog | 0.11 | 0.26 | 0.63 |
| insight_generic | 0.02 | 0.29 | 0.69 |
| insight_global | 0.02 | 0.64 | 0.35 |
| predicate_relax | 0.19 | 0.04 | 0.77 |
| random | 0.01 | 0.01 | 0.99 |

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
    GP   NaN       321    0.146      0.629

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

