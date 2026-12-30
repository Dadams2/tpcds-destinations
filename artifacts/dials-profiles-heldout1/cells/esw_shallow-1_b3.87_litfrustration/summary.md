# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=21 sessions; best trajectory goal_recog 0.75 vs best reference current 0.11 (gap +0.63, p=0.000356); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.10 |
| goal_recog | 0.67 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.14 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.15 |
| goal_recog | 0.74 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.30 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.47 |
| goal_recog | 0.59 |
| insight_generic | 0.23 |
| insight_global | 0.28 |
| predicate_relax | 0.52 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.63 | 0.63 | 0.78 | 0.78 | 1.00 |
| ('GP', 'current') | 0.11 | 0.11 | 0.15 | 0.11 | 0.15 |
| ('GP', 'goal_recog') | 0.85 | 0.85 | 0.81 | 0.74 | 0.74 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.15 | 0.15 | 0.30 | 0.26 | 0.30 |
| ('GP', 'random') | 0.00 | 0.00 | 0.04 | 0.04 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 27.00 | 0.11 | 1.00 | 0.26 | 0.79 | 0.37 | 0.78 | 0.73 |
| current | 27.00 | 0.93 | 0.14 | 1.00 | 0.07 | 1.00 | 0.11 | 1.00 |
| goal_recog | 43.00 | 0.62 | 0.18 | 0.46 | 0.50 | 0.74 | 0.65 | 1.00 |
| insight_generic | 43.00 | 0.90 | 0.18 | 0.29 | 0.14 | 0.46 | 0.07 | 1.00 |
| insight_global | 43.00 | 0.89 | 0.18 | 0.29 | 0.14 | 0.46 | 0.09 | 1.00 |
| predicate_relax | 27.00 | 0.74 | 0.29 | 0.40 | 0.21 | 1.00 | 0.18 | 1.00 |
| random | 43.00 | 1.00 | 0.00 | 0.91 | 0.00 | 0.91 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.29 | 0.38 | 0.33 |
| current | 0.11 | 0.00 | 0.89 |
| goal_recog | 0.22 | 0.25 | 0.53 |
| insight_generic | 0.01 | 0.39 | 0.59 |
| insight_global | 0.02 | 0.88 | 0.10 |
| predicate_relax | 0.18 | 0.10 | 0.73 |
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
    GP   NaN       290    0.162      0.519

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

