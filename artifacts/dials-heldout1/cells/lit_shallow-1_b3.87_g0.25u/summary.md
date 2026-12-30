# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=77 sessions; best trajectory attention_belief 0.34 vs best reference insight_global 0.12 (gap +0.22, p=0.000214); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.04 |
| goal_recog | 0.19 |
| insight_generic | 0.08 |
| insight_global | 0.12 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.05 |
| goal_recog | 0.32 |
| insight_generic | 0.07 |
| insight_global | 0.10 |
| predicate_relax | 0.15 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.28 |
| goal_recog | 0.35 |
| insight_generic | 0.32 |
| insight_global | 0.38 |
| predicate_relax | 0.33 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.56 | 0.53 | 0.44 | 0.45 | 0.54 |
| ('GP', 'current') | 0.06 | 0.06 | 0.03 | 0.04 | 0.07 |
| ('GP', 'goal_recog') | 0.35 | 0.35 | 0.36 | 0.33 | 0.32 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.12 | 0.13 | 0.15 |
| ('GP', 'random') | 0.03 | 0.03 | 0.03 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 431.00 | 0.61 | 0.35 | 0.23 | 0.37 | 0.45 | 0.32 | 0.99 |
| current | 438.00 | 0.93 | 0.10 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 584.00 | 0.93 | 0.01 | 0.36 | 0.05 | 0.69 | 0.16 | 1.00 |
| insight_generic | 584.00 | 0.98 | 0.00 | 0.19 | 0.04 | 0.59 | 0.03 | 1.00 |
| insight_global | 584.00 | 0.97 | 0.00 | 0.19 | 0.04 | 0.59 | 0.06 | 1.00 |
| predicate_relax | 438.00 | 0.82 | 0.20 | 0.21 | 0.13 | 0.46 | 0.10 | 1.00 |
| random | 584.00 | 0.98 | 0.01 | 0.79 | 0.02 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.42 | 0.41 |
| current | 0.06 | 0.05 | 0.88 |
| goal_recog | 0.07 | 0.41 | 0.51 |
| insight_generic | 0.01 | 0.32 | 0.68 |
| insight_global | 0.01 | 0.64 | 0.34 |
| predicate_relax | 0.06 | 0.10 | 0.84 |
| random | 0.00 | 0.06 | 0.94 |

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
    GP   NaN       321    0.442      0.412

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

