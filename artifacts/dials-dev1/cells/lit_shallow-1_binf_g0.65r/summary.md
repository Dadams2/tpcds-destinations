# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=47 sessions; best trajectory attention_belief 0.25 vs best reference insight_global 0.06 (gap +0.19, p=4.14e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.00 |
| goal_recog | 0.11 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.17 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.04 |
| goal_recog | 0.19 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.17 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.33 |
| goal_recog | 0.31 |
| insight_generic | 0.23 |
| insight_global | 0.27 |
| predicate_relax | 0.34 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.44 | 0.44 | 0.35 | 0.24 | 0.35 |
| ('GP', 'current') | 0.13 | 0.11 | 0.09 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.37 | 0.35 | 0.32 | 0.20 | 0.18 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.20 | 0.18 | 0.13 | 0.15 | 0.17 |
| ('GP', 'random') | 0.02 | 0.06 | 0.02 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 292.00 | 0.64 | 0.47 | 0.23 | 0.34 | 0.44 | 0.24 | 1.00 |
| current | 295.00 | 0.94 | 0.08 | 1.00 | 0.05 | 1.00 | 0.04 | 1.00 |
| goal_recog | 389.00 | 0.93 | 0.05 | 0.35 | 0.06 | 0.67 | 0.14 | 1.00 |
| insight_generic | 389.00 | 0.99 | 0.00 | 0.30 | 0.02 | 0.60 | 0.01 | 1.00 |
| insight_global | 389.00 | 0.98 | 0.02 | 0.30 | 0.03 | 0.60 | 0.02 | 1.00 |
| predicate_relax | 295.00 | 0.78 | 0.22 | 0.21 | 0.18 | 0.46 | 0.12 | 1.00 |
| random | 389.00 | 0.96 | 0.05 | 0.79 | 0.03 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.55 | 0.35 |
| current | 0.04 | 0.02 | 0.93 |
| goal_recog | 0.07 | 0.46 | 0.46 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.01 | 0.80 | 0.20 |
| predicate_relax | 0.06 | 0.24 | 0.70 |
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
    GP   NaN       161    0.435      0.299

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

