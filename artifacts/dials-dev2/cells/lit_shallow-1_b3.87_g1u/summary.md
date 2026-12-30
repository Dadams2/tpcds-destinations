# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory attention_belief 0.15 vs best reference insight_generic 0.33 (gap -0.18, p=0.625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.33 |
| insight_global | 0.33 |
| predicate_relax | 0.17 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.33 |
| insight_global | 0.33 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.33 |
| goal_recog | 0.32 |
| insight_generic | 0.50 |
| insight_global | 0.52 |
| predicate_relax | 0.37 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.17 | 0.17 | 0.00 | 0.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.17 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_generic') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'insight_global') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'predicate_relax') | 0.00 | 0.17 | 0.17 | 0.17 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 57.00 | 0.75 | 0.36 | 0.24 | 0.29 | 0.34 | 0.21 | 1.00 |
| current | 68.00 | 0.96 | 0.06 | 1.00 | 0.03 | 1.00 | 0.01 | 1.00 |
| goal_recog | 77.00 | 0.95 | 0.00 | 0.40 | 0.08 | 0.67 | 0.05 | 0.99 |
| insight_generic | 77.00 | 0.67 | 0.68 | 0.30 | 0.34 | 0.72 | 0.22 | 0.90 |
| insight_global | 77.00 | 0.67 | 0.68 | 0.30 | 0.34 | 0.72 | 0.22 | 0.90 |
| predicate_relax | 68.00 | 0.86 | 0.18 | 0.27 | 0.12 | 0.54 | 0.07 | 1.00 |
| random | 77.00 | 1.00 | 0.00 | 0.79 | 0.00 | 0.79 | 0.01 | 0.97 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.05 | 0.52 | 0.43 |
| current | 0.01 | 0.00 | 0.98 |
| goal_recog | 0.04 | 0.45 | 0.51 |
| insight_generic | 0.04 | 0.46 | 0.50 |
| insight_global | 0.04 | 0.54 | 0.41 |
| predicate_relax | 0.02 | 0.13 | 0.85 |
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
    GP   NaN       161    0.149      0.232

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

