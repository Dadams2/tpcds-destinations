# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=155 sessions; best trajectory attention_belief 0.41 vs best reference insight_global 0.14 (gap +0.27, p=1.04e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.08 |
| goal_recog | 0.28 |
| insight_generic | 0.08 |
| insight_global | 0.14 |
| predicate_relax | 0.17 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.76 |
| current | 0.10 |
| goal_recog | 0.44 |
| insight_generic | 0.07 |
| insight_global | 0.13 |
| predicate_relax | 0.22 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.38 |
| goal_recog | 0.40 |
| insight_generic | 0.28 |
| insight_global | 0.38 |
| predicate_relax | 0.45 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.47 | 0.49 | 0.52 | 0.74 |
| ('GP', 'current') | 0.09 | 0.08 | 0.09 | 0.10 | 0.09 |
| ('GP', 'goal_recog') | 0.30 | 0.32 | 0.36 | 0.37 | 0.44 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('GP', 'predicate_relax') | 0.11 | 0.13 | 0.16 | 0.16 | 0.22 |
| ('GP', 'random') | 0.04 | 0.03 | 0.04 | 0.05 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 742.00 | 0.43 | 0.64 | 0.19 | 0.54 | 0.46 | 0.48 | 1.00 |
| current | 748.00 | 0.89 | 0.12 | 1.00 | 0.13 | 1.00 | 0.13 | 1.00 |
| goal_recog | 904.00 | 0.68 | 0.31 | 0.39 | 0.30 | 0.77 | 0.28 | 1.00 |
| insight_generic | 904.00 | 0.95 | 0.06 | 0.41 | 0.07 | 0.50 | 0.07 | 1.00 |
| insight_global | 904.00 | 0.90 | 0.11 | 0.41 | 0.12 | 0.50 | 0.14 | 1.00 |
| predicate_relax | 748.00 | 0.74 | 0.26 | 0.21 | 0.21 | 0.50 | 0.16 | 1.00 |
| random | 904.00 | 0.97 | 0.03 | 0.79 | 0.03 | 0.79 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.37 | 0.40 |
| current | 0.13 | 0.02 | 0.85 |
| goal_recog | 0.12 | 0.33 | 0.55 |
| insight_generic | 0.01 | 0.31 | 0.67 |
| insight_global | 0.03 | 0.63 | 0.34 |
| predicate_relax | 0.08 | 0.07 | 0.84 |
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
    GP   NaN       321    0.692       0.62

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

