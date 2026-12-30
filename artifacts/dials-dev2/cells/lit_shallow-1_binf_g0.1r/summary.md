# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=53 sessions; best trajectory attention_belief 0.30 vs best reference current 0.10 (gap +0.20, p=3.68e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.08 |
| goal_recog | 0.19 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.11 |
| goal_recog | 0.34 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.31 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.29 |
| goal_recog | 0.37 |
| insight_generic | 0.26 |
| insight_global | 0.26 |
| predicate_relax | 0.36 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.48 | 0.53 | 0.42 | 0.55 |
| ('GP', 'current') | 0.11 | 0.18 | 0.14 | 0.10 | 0.11 |
| ('GP', 'goal_recog') | 0.34 | 0.32 | 0.40 | 0.35 | 0.35 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.18 | 0.26 | 0.21 | 0.16 | 0.31 |
| ('GP', 'random') | 0.02 | 0.07 | 0.05 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 288.00 | 0.44 | 0.69 | 0.19 | 0.54 | 0.41 | 0.35 | 1.00 |
| current | 289.00 | 0.92 | 0.12 | 1.00 | 0.09 | 1.00 | 0.08 | 1.00 |
| goal_recog | 350.00 | 0.81 | 0.24 | 0.46 | 0.20 | 0.77 | 0.22 | 1.00 |
| insight_generic | 350.00 | 0.93 | 0.08 | 0.17 | 0.07 | 0.38 | 0.07 | 1.00 |
| insight_global | 350.00 | 0.89 | 0.08 | 0.17 | 0.15 | 0.38 | 0.11 | 1.00 |
| predicate_relax | 289.00 | 0.72 | 0.29 | 0.20 | 0.26 | 0.61 | 0.17 | 1.00 |
| random | 350.00 | 0.97 | 0.04 | 0.79 | 0.03 | 0.79 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.38 | 0.47 |
| current | 0.08 | 0.02 | 0.90 |
| goal_recog | 0.10 | 0.34 | 0.56 |
| insight_generic | 0.01 | 0.51 | 0.48 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.11 | 0.10 | 0.79 |
| random | 0.00 | 0.05 | 0.94 |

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
    GP   NaN       161    0.522      0.436

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

