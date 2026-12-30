# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory attention_belief 0.94 vs best reference current 0.14 (gap +0.80, p=0.0312); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.14 |
| goal_recog | 0.86 |
| insight_generic | 0.00 |
| insight_global | 0.14 |
| predicate_relax | 0.29 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.17 |
| goal_recog | 0.92 |
| insight_generic | 0.00 |
| insight_global | 0.08 |
| predicate_relax | 0.25 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| current | 0.54 |
| goal_recog | 0.63 |
| insight_generic | 0.27 |
| insight_global | 0.21 |
| predicate_relax | 0.59 |
| random | 0.49 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.92 | 1.00 | 1.00 | 0.92 | 1.00 |
| ('GP', 'current') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'goal_recog') | 0.92 | 0.92 | 0.92 | 0.83 | 0.92 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.17 | 0.17 | 0.17 | 0.17 | 0.25 |
| ('GP', 'random') | 0.00 | 0.00 | 0.08 | 0.08 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 25.00 | 0.00 | 1.00 | 0.53 | 1.00 | 0.54 | 0.96 | 0.97 |
| current | 25.00 | 0.94 | 0.17 | 1.00 | 0.08 | 1.00 | 0.04 | 1.00 |
| goal_recog | 29.00 | 0.77 | 0.14 | 0.58 | 0.07 | 0.61 | 0.48 | 1.00 |
| insight_generic | 29.00 | 1.00 | 0.00 | 0.80 | 0.00 | 0.80 | 0.00 | 1.00 |
| insight_global | 29.00 | 1.00 | 0.00 | 0.80 | 0.00 | 0.80 | 0.03 | 1.00 |
| predicate_relax | 25.00 | 0.85 | 0.17 | 1.00 | 0.17 | 1.00 | 0.08 | 1.00 |
| random | 29.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 0.96 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.31 | 0.42 | 0.26 |
| current | 0.04 | 0.00 | 0.96 |
| goal_recog | 0.20 | 0.09 | 0.71 |
| insight_generic | 0.00 | 0.41 | 0.59 |
| insight_global | 0.01 | 0.53 | 0.46 |
| predicate_relax | 0.07 | 0.00 | 0.93 |
| random | 0.00 | 0.07 | 0.93 |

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
    GP   NaN       229    0.083      0.341

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

