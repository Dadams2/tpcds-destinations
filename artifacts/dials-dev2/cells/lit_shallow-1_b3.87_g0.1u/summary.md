# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=48 sessions; best trajectory attention_belief 0.35 vs best reference insight_global 0.08 (gap +0.27, p=5.45e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.08 |
| goal_recog | 0.12 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.12 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.11 |
| goal_recog | 0.23 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.18 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.30 |
| goal_recog | 0.28 |
| insight_generic | 0.29 |
| insight_global | 0.30 |
| predicate_relax | 0.37 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.54 | 0.41 | 0.38 | 0.46 |
| ('GP', 'current') | 0.05 | 0.07 | 0.05 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.27 | 0.30 | 0.29 | 0.23 | 0.25 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.05 | 0.07 | 0.07 | 0.14 | 0.14 |
| ('GP', 'random') | 0.02 | 0.00 | 0.04 | 0.05 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 287.00 | 0.48 | 0.64 | 0.17 | 0.51 | 0.35 | 0.39 | 1.00 |
| current | 294.00 | 0.89 | 0.14 | 1.00 | 0.10 | 1.00 | 0.10 | 1.00 |
| goal_recog | 372.00 | 0.72 | 0.39 | 0.53 | 0.21 | 0.71 | 0.22 | 1.00 |
| insight_generic | 372.00 | 0.96 | 0.05 | 0.30 | 0.03 | 0.38 | 0.04 | 1.00 |
| insight_global | 372.00 | 0.94 | 0.05 | 0.30 | 0.06 | 0.38 | 0.05 | 1.00 |
| predicate_relax | 294.00 | 0.87 | 0.12 | 0.25 | 0.12 | 0.54 | 0.10 | 1.00 |
| random | 372.00 | 0.98 | 0.02 | 0.79 | 0.02 | 0.79 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.46 | 0.37 |
| current | 0.10 | 0.02 | 0.88 |
| goal_recog | 0.10 | 0.42 | 0.48 |
| insight_generic | 0.01 | 0.47 | 0.53 |
| insight_global | 0.01 | 0.81 | 0.18 |
| predicate_relax | 0.04 | 0.15 | 0.81 |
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
    GP   NaN       161     0.46      0.413

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

