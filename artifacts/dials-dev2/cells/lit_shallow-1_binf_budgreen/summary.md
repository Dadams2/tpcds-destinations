# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=85 sessions; best trajectory attention_belief 0.37 vs best reference insight_global 0.08 (gap +0.29, p=4.6e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.07 |
| goal_recog | 0.28 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.18 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| current | 0.15 |
| goal_recog | 0.47 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.40 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.34 |
| goal_recog | 0.43 |
| insight_generic | 0.28 |
| insight_global | 0.28 |
| predicate_relax | 0.40 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.42 | 0.48 | 0.54 | 0.54 | 0.76 |
| ('GP', 'current') | 0.09 | 0.12 | 0.12 | 0.12 | 0.15 |
| ('GP', 'goal_recog') | 0.40 | 0.34 | 0.42 | 0.41 | 0.47 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.23 | 0.25 | 0.21 | 0.25 | 0.40 |
| ('GP', 'random') | 0.02 | 0.05 | 0.03 | 0.05 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 447.00 | 0.33 | 0.77 | 0.14 | 0.68 | 0.33 | 0.48 | 1.00 |
| current | 453.00 | 0.91 | 0.10 | 1.00 | 0.09 | 1.00 | 0.08 | 1.00 |
| goal_recog | 547.00 | 0.65 | 0.33 | 0.52 | 0.33 | 0.82 | 0.30 | 1.00 |
| insight_generic | 547.00 | 0.94 | 0.05 | 0.28 | 0.06 | 0.51 | 0.06 | 1.00 |
| insight_global | 547.00 | 0.92 | 0.05 | 0.28 | 0.11 | 0.51 | 0.10 | 1.00 |
| predicate_relax | 453.00 | 0.60 | 0.42 | 0.19 | 0.36 | 0.50 | 0.24 | 1.00 |
| random | 547.00 | 0.97 | 0.04 | 0.79 | 0.03 | 0.79 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.34 | 0.46 |
| current | 0.08 | 0.00 | 0.92 |
| goal_recog | 0.15 | 0.32 | 0.53 |
| insight_generic | 0.01 | 0.41 | 0.58 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.17 | 0.05 | 0.78 |
| random | 0.01 | 0.04 | 0.96 |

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
    GP   NaN       161    0.733      0.617

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

