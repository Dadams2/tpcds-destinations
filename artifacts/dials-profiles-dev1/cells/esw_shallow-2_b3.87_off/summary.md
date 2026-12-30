# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=133 sessions; best trajectory goal_recog 0.53 vs best reference insight_global 0.08 (gap +0.45, p=5.81e-15); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.05 |
| goal_recog | 0.83 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.18 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.72 |
| current | 0.08 |
| goal_recog | 0.86 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.25 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.48 |
| goal_recog | 0.86 |
| insight_generic | 0.28 |
| insight_global | 0.29 |
| predicate_relax | 0.54 |
| random | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.11 | 0.17 | 0.27 | 0.26 | 0.47 |
| ('GP', 'current') | 0.02 | 0.03 | 0.04 | 0.03 | 0.06 |
| ('GP', 'goal_recog') | 0.22 | 0.43 | 0.59 | 0.71 | 0.86 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.03 | 0.05 | 0.10 | 0.09 | 0.15 |
| ('GP', 'random') | 0.01 | 0.02 | 0.02 | 0.01 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1398.00 | 0.24 | 0.85 | 0.12 | 0.80 | 0.31 | 0.53 | 0.99 |
| current | 1452.00 | 0.93 | 0.06 | 1.00 | 0.10 | 1.00 | 0.08 | 1.00 |
| goal_recog | 3442.00 | 0.19 | 0.92 | 0.13 | 0.86 | 0.39 | 0.58 | 1.00 |
| insight_generic | 3442.00 | 0.95 | 0.05 | 0.28 | 0.04 | 0.48 | 0.05 | 1.00 |
| insight_global | 3442.00 | 0.94 | 0.05 | 0.28 | 0.06 | 0.48 | 0.06 | 1.00 |
| predicate_relax | 1452.00 | 0.77 | 0.24 | 0.23 | 0.24 | 0.48 | 0.18 | 1.00 |
| random | 3442.00 | 0.99 | 0.01 | 0.92 | 0.01 | 0.92 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.36 | 0.43 |
| current | 0.08 | 0.01 | 0.92 |
| goal_recog | 0.28 | 0.30 | 0.41 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.01 | 0.80 | 0.18 |
| predicate_relax | 0.09 | 0.10 | 0.81 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       313    0.425      0.556

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

