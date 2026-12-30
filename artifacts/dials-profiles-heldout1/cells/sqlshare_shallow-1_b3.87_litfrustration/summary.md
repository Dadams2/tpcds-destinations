# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=13 sessions; best trajectory attention_belief 0.85 vs best reference current 0.27 (gap +0.58, p=0.00781); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.92 |
| current | 0.31 |
| goal_recog | 0.92 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.31 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.91 |
| current | 0.22 |
| goal_recog | 0.91 |
| insight_generic | 0.09 |
| insight_global | 0.09 |
| predicate_relax | 0.22 |
| random | 0.09 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.55 |
| goal_recog | 0.74 |
| insight_generic | 0.24 |
| insight_global | 0.35 |
| predicate_relax | 0.61 |
| random | 0.49 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.87 | 0.87 | 0.91 | 0.91 | 0.91 |
| ('GP', 'current') | 0.17 | 0.17 | 0.22 | 0.22 | 0.22 |
| ('GP', 'goal_recog') | 0.87 | 0.87 | 0.91 | 0.91 | 0.91 |
| ('GP', 'insight_generic') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.17 | 0.17 | 0.22 | 0.22 | 0.22 |
| ('GP', 'random') | 0.04 | 0.04 | 0.04 | 0.04 | 0.09 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 24.00 | 0.13 | 0.83 | 0.35 | 0.83 | 0.47 | 0.88 | 0.92 |
| current | 24.00 | 0.76 | 0.17 | 1.00 | 0.33 | 1.00 | 0.38 | 1.00 |
| goal_recog | 24.00 | 0.21 | 0.50 | 0.55 | 0.75 | 0.93 | 0.88 | 1.00 |
| insight_generic | 24.00 | 0.73 | 0.33 | 0.46 | 0.17 | 0.46 | 0.08 | 1.00 |
| insight_global | 24.00 | 0.73 | 0.33 | 0.46 | 0.17 | 0.46 | 0.08 | 0.80 |
| predicate_relax | 24.00 | 0.72 | 0.17 | 1.00 | 0.33 | 1.00 | 0.38 | 1.00 |
| random | 24.00 | 1.00 | 0.00 | 0.86 | 0.00 | 0.86 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.48 | 0.17 | 0.35 |
| current | 0.38 | 0.00 | 0.62 |
| goal_recog | 0.47 | 0.17 | 0.37 |
| insight_generic | 0.02 | 0.39 | 0.59 |
| insight_global | 0.02 | 0.90 | 0.08 |
| predicate_relax | 0.34 | 0.00 | 0.66 |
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
    GP   NaN       290    0.145      0.477

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

