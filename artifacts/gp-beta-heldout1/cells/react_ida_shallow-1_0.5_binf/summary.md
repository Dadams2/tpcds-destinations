# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=59 sessions; best trajectory attention_belief 0.99 vs best reference current 0.15 (gap +0.84, p=2.46e-12); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.15 |
| goal_recog | 0.92 |
| insight_generic | 0.07 |
| insight_global | 0.08 |
| predicate_relax | 0.47 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.13 |
| goal_recog | 0.94 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.47 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.85 |
| current | 0.60 |
| goal_recog | 0.86 |
| insight_generic | 0.26 |
| insight_global | 0.31 |
| predicate_relax | 0.74 |
| random | 0.49 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.99 | 0.99 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('GP', 'goal_recog') | 0.91 | 0.91 | 0.95 | 0.95 | 0.94 |
| ('GP', 'insight_generic') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.51 | 0.53 | 0.51 | 0.49 | 0.47 |
| ('GP', 'random') | 0.04 | 0.05 | 0.05 | 0.03 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 216.00 | 0.00 | 1.00 | 0.08 | 1.00 | 0.28 | 0.99 | 0.82 |
| current | 216.00 | 0.94 | 0.06 | 1.00 | 0.03 | 1.00 | 0.14 | 1.00 |
| goal_recog | 216.00 | 0.11 | 0.85 | 0.52 | 0.91 | 0.73 | 0.93 | 0.99 |
| insight_generic | 216.00 | 0.94 | 0.04 | 0.29 | 0.07 | 0.57 | 0.05 | 1.00 |
| insight_global | 216.00 | 0.94 | 0.04 | 0.29 | 0.07 | 0.57 | 0.06 | 1.00 |
| predicate_relax | 216.00 | 0.27 | 0.87 | 0.08 | 0.60 | 0.43 | 0.53 | 1.00 |
| random | 216.00 | 0.98 | 0.00 | 0.80 | 0.00 | 0.80 | 0.04 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.47 | 0.24 | 0.29 |
| current | 0.14 | 0.00 | 0.86 |
| goal_recog | 0.54 | 0.21 | 0.25 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.01 | 0.85 | 0.13 |
| predicate_relax | 0.39 | 0.02 | 0.59 |
| random | 0.01 | 0.04 | 0.95 |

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
    GP   NaN       294    0.367      0.922

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

