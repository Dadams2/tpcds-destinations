# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=26 sessions; best trajectory attention_belief 0.86 vs best reference insight_global 0.15 (gap +0.71, p=0.000107); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.12 |
| goal_recog | 0.38 |
| insight_generic | 0.04 |
| insight_global | 0.15 |
| predicate_relax | 0.19 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.22 |
| goal_recog | 0.44 |
| insight_generic | 0.03 |
| insight_global | 0.12 |
| predicate_relax | 0.16 |
| random | 0.09 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.55 |
| goal_recog | 0.50 |
| insight_generic | 0.19 |
| insight_global | 0.30 |
| predicate_relax | 0.57 |
| random | 0.46 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.91 | 0.91 | 0.97 | 0.94 | 1.00 |
| ('GP', 'current') | 0.19 | 0.19 | 0.19 | 0.19 | 0.22 |
| ('GP', 'goal_recog') | 0.34 | 0.34 | 0.47 | 0.44 | 0.44 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.16 | 0.16 | 0.16 | 0.19 | 0.16 |
| ('GP', 'random') | 0.03 | 0.03 | 0.00 | 0.03 | 0.09 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 84.00 | 0.10 | 0.81 | 0.55 | 0.88 | 0.59 | 0.92 | 0.95 |
| current | 84.00 | 0.89 | 0.00 | 1.00 | 0.21 | 1.00 | 0.18 | 1.00 |
| goal_recog | 84.00 | 0.58 | 0.29 | 0.54 | 0.48 | 0.79 | 0.38 | 0.98 |
| insight_generic | 84.00 | 1.00 | 0.00 | 0.09 | 0.00 | 0.21 | 0.04 | 1.00 |
| insight_global | 84.00 | 0.98 | 0.00 | 0.09 | 0.00 | 0.21 | 0.10 | 1.00 |
| predicate_relax | 84.00 | 0.85 | 0.14 | 0.17 | 0.14 | 0.43 | 0.19 | 1.00 |
| random | 84.00 | 0.98 | 0.00 | 0.81 | 0.02 | 0.81 | 0.02 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.42 | 0.35 | 0.23 |
| current | 0.18 | 0.02 | 0.80 |
| goal_recog | 0.10 | 0.41 | 0.48 |
| insight_generic | 0.01 | 0.26 | 0.74 |
| insight_global | 0.02 | 0.67 | 0.31 |
| predicate_relax | 0.05 | 0.08 | 0.87 |
| random | 0.01 | 0.06 | 0.94 |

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
    GP   NaN       300     0.16      0.387

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

