# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=26 sessions; best trajectory goal_recog 0.49 vs best reference current 0.12 (gap +0.37, p=0.000409); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.12 |
| goal_recog | 0.38 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.25 |
| goal_recog | 0.46 |
| insight_generic | 0.07 |
| insight_global | 0.07 |
| predicate_relax | 0.18 |
| random | 0.11 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.33 |
| goal_recog | 0.45 |
| insight_generic | 0.27 |
| insight_global | 0.26 |
| predicate_relax | 0.33 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.54 | 0.50 | 0.36 | 0.43 | 0.57 |
| ('GP', 'current') | 0.14 | 0.11 | 0.07 | 0.11 | 0.18 |
| ('GP', 'goal_recog') | 0.71 | 0.54 | 0.46 | 0.46 | 0.39 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.11 | 0.11 | 0.07 | 0.07 | 0.11 |
| ('GP', 'random') | 0.11 | 0.00 | 0.00 | 0.07 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 197.00 | 0.41 | 0.49 | 0.27 | 0.66 | 0.36 | 0.47 | 0.95 |
| current | 205.00 | 0.74 | 0.35 | 1.00 | 0.24 | 1.00 | 0.24 | 1.00 |
| goal_recog | 375.00 | 0.67 | 0.24 | 0.40 | 0.38 | 0.73 | 0.38 | 1.00 |
| insight_generic | 375.00 | 0.99 | 0.00 | 0.29 | 0.00 | 0.37 | 0.04 | 1.00 |
| insight_global | 375.00 | 0.99 | 0.00 | 0.29 | 0.00 | 0.37 | 0.04 | 1.00 |
| predicate_relax | 205.00 | 0.81 | 0.20 | 0.27 | 0.22 | 0.52 | 0.22 | 1.00 |
| random | 375.00 | 0.97 | 0.03 | 0.91 | 0.03 | 0.91 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.33 | 0.49 |
| current | 0.24 | 0.00 | 0.76 |
| goal_recog | 0.19 | 0.28 | 0.52 |
| insight_generic | 0.01 | 0.47 | 0.52 |
| insight_global | 0.01 | 0.81 | 0.18 |
| predicate_relax | 0.07 | 0.05 | 0.88 |
| random | 0.01 | 0.02 | 0.97 |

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
    GP   NaN       161     0.18       0.33

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

