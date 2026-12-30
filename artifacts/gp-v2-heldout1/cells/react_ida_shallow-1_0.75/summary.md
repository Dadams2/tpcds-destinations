# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=48 sessions; best trajectory attention_belief 0.92 vs best reference current 0.16 (gap +0.76, p=4.97e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.15 |
| goal_recog | 0.42 |
| insight_generic | 0.00 |
| insight_global | 0.04 |
| predicate_relax | 0.10 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.98 |
| current | 0.20 |
| goal_recog | 0.54 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.21 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| current | 0.56 |
| goal_recog | 0.56 |
| insight_generic | 0.19 |
| insight_global | 0.28 |
| predicate_relax | 0.55 |
| random | 0.50 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.96 | 0.95 | 0.93 | 0.91 | 0.98 |
| ('GP', 'current') | 0.20 | 0.18 | 0.20 | 0.18 | 0.20 |
| ('GP', 'goal_recog') | 0.43 | 0.43 | 0.55 | 0.50 | 0.54 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.18 | 0.18 | 0.14 | 0.16 | 0.21 |
| ('GP', 'random') | 0.07 | 0.05 | 0.04 | 0.04 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 229.00 | 0.08 | 0.95 | 0.33 | 0.90 | 0.61 | 0.92 | 0.98 |
| current | 234.00 | 0.82 | 0.24 | 1.00 | 0.23 | 1.00 | 0.15 | 1.00 |
| goal_recog | 234.00 | 0.47 | 0.60 | 0.36 | 0.66 | 0.64 | 0.53 | 1.00 |
| insight_generic | 234.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.61 | 0.00 | 1.00 |
| insight_global | 234.00 | 0.99 | 0.00 | 0.37 | 0.00 | 0.61 | 0.03 | 1.00 |
| predicate_relax | 234.00 | 0.87 | 0.10 | 0.28 | 0.11 | 0.52 | 0.13 | 1.00 |
| random | 234.00 | 0.96 | 0.03 | 0.83 | 0.05 | 0.83 | 0.06 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.37 | 0.28 | 0.35 |
| current | 0.15 | 0.00 | 0.85 |
| goal_recog | 0.16 | 0.25 | 0.59 |
| insight_generic | 0.00 | 0.22 | 0.78 |
| insight_global | 0.01 | 0.76 | 0.23 |
| predicate_relax | 0.04 | 0.06 | 0.90 |
| random | 0.01 | 0.05 | 0.94 |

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
    GP   NaN       450    0.182       0.43

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

