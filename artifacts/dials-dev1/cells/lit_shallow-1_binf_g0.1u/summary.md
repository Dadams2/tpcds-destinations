# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=54 sessions; best trajectory attention_belief 0.35 vs best reference insight_global 0.09 (gap +0.25, p=0.00011); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.07 |
| goal_recog | 0.19 |
| insight_generic | 0.07 |
| insight_global | 0.09 |
| predicate_relax | 0.15 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.11 |
| goal_recog | 0.35 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.27 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.31 |
| goal_recog | 0.38 |
| insight_generic | 0.30 |
| insight_global | 0.30 |
| predicate_relax | 0.36 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.49 | 0.56 | 0.52 | 0.44 | 0.54 |
| ('GP', 'current') | 0.13 | 0.14 | 0.11 | 0.10 | 0.11 |
| ('GP', 'goal_recog') | 0.46 | 0.43 | 0.48 | 0.33 | 0.35 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.24 | 0.32 | 0.16 | 0.16 | 0.25 |
| ('GP', 'random') | 0.03 | 0.06 | 0.03 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 333.00 | 0.47 | 0.63 | 0.18 | 0.49 | 0.37 | 0.35 | 1.00 |
| current | 334.00 | 0.93 | 0.07 | 1.00 | 0.06 | 1.00 | 0.07 | 1.00 |
| goal_recog | 409.00 | 0.82 | 0.16 | 0.41 | 0.20 | 0.75 | 0.24 | 1.00 |
| insight_generic | 409.00 | 0.94 | 0.06 | 0.30 | 0.03 | 0.38 | 0.08 | 1.00 |
| insight_global | 409.00 | 0.90 | 0.06 | 0.30 | 0.10 | 0.38 | 0.11 | 1.00 |
| predicate_relax | 334.00 | 0.69 | 0.39 | 0.15 | 0.26 | 0.41 | 0.20 | 1.00 |
| random | 409.00 | 0.97 | 0.04 | 0.79 | 0.03 | 0.79 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.41 | 0.43 |
| current | 0.07 | 0.03 | 0.90 |
| goal_recog | 0.14 | 0.39 | 0.47 |
| insight_generic | 0.02 | 0.51 | 0.47 |
| insight_global | 0.02 | 0.77 | 0.20 |
| predicate_relax | 0.13 | 0.18 | 0.69 |
| random | 0.00 | 0.05 | 0.95 |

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
    GP   NaN       161    0.491      0.413

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

