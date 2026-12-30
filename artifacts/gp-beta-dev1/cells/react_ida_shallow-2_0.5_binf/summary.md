# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=18 sessions; best trajectory goal_recog 0.40 vs best reference insight_generic 0.06 (gap +0.35, p=0.00195); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.06 |
| goal_recog | 0.61 |
| insight_generic | 0.06 |
| insight_global | 0.06 |
| predicate_relax | 0.22 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| current | 0.05 |
| goal_recog | 0.70 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.35 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.51 |
| goal_recog | 0.82 |
| insight_generic | 0.33 |
| insight_global | 0.31 |
| predicate_relax | 0.59 |
| random | 0.44 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.25 | 0.45 | 0.60 | 0.60 |
| ('GP', 'current') | 0.05 | 0.00 | 0.05 | 0.05 | 0.05 |
| ('GP', 'goal_recog') | 0.25 | 0.30 | 0.45 | 0.55 | 0.70 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.05 | 0.05 | 0.20 | 0.35 | 0.35 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 60.00 | 0.03 | 1.00 | 0.10 | 1.00 | 0.20 | 0.85 | 0.84 |
| current | 60.00 | 0.96 | 0.00 | 1.00 | 0.00 | 1.00 | 0.07 | 1.00 |
| goal_recog | 137.00 | 0.46 | 0.50 | 0.08 | 0.56 | 0.35 | 0.39 | 0.97 |
| insight_generic | 137.00 | 0.99 | 0.00 | 0.14 | 0.00 | 0.27 | 0.07 | 1.00 |
| insight_global | 137.00 | 0.99 | 0.00 | 0.14 | 0.00 | 0.27 | 0.07 | 1.00 |
| predicate_relax | 60.00 | 0.43 | 0.40 | 0.24 | 0.57 | 0.45 | 0.45 | 1.00 |
| random | 137.00 | 1.00 | 0.00 | 0.97 | 0.00 | 0.97 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.47 | 0.29 |
| current | 0.07 | 0.00 | 0.93 |
| goal_recog | 0.18 | 0.43 | 0.39 |
| insight_generic | 0.01 | 0.55 | 0.44 |
| insight_global | 0.01 | 0.80 | 0.19 |
| predicate_relax | 0.22 | 0.15 | 0.63 |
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
    GP   NaN       161    0.124      0.971

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

