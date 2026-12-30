# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=23 sessions; best trajectory goal_recog 0.41 vs best reference insight_generic 0.13 (gap +0.28, p=0.0352); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.04 |
| goal_recog | 0.48 |
| insight_generic | 0.13 |
| insight_global | 0.13 |
| predicate_relax | 0.30 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.12 |
| goal_recog | 0.58 |
| insight_generic | 0.12 |
| insight_global | 0.12 |
| predicate_relax | 0.31 |
| random | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.54 |
| goal_recog | 0.74 |
| insight_generic | 0.28 |
| insight_global | 0.31 |
| predicate_relax | 0.59 |
| random | 0.50 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.15 | 0.35 | 0.35 | 0.46 | 0.61 |
| ('GP', 'current') | 0.00 | 0.00 | 0.04 | 0.04 | 0.12 |
| ('GP', 'goal_recog') | 0.27 | 0.42 | 0.50 | 0.50 | 0.58 |
| ('GP', 'insight_generic') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.00 | 0.08 | 0.08 | 0.19 | 0.31 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 78.00 | 0.03 | 1.00 | 0.12 | 1.00 | 0.20 | 0.78 | 0.89 |
| current | 78.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.06 | 1.00 |
| goal_recog | 185.00 | 0.38 | 0.67 | 0.08 | 0.65 | 0.36 | 0.49 | 0.98 |
| insight_generic | 185.00 | 0.76 | 0.43 | 0.29 | 0.25 | 0.47 | 0.23 | 1.00 |
| insight_global | 185.00 | 0.76 | 0.43 | 0.29 | 0.25 | 0.47 | 0.23 | 0.83 |
| predicate_relax | 78.00 | 0.58 | 0.40 | 0.09 | 0.36 | 0.29 | 0.24 | 1.00 |
| random | 185.00 | 1.00 | 0.00 | 0.97 | 0.00 | 0.97 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.28 | 0.48 |
| current | 0.06 | 0.00 | 0.94 |
| goal_recog | 0.19 | 0.33 | 0.48 |
| insight_generic | 0.05 | 0.41 | 0.54 |
| insight_global | 0.05 | 0.83 | 0.12 |
| predicate_relax | 0.13 | 0.07 | 0.81 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       294    0.088       0.95

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

