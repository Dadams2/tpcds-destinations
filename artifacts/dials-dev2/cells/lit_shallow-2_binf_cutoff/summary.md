# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=76 sessions; best trajectory goal_recog 0.40 vs best reference insight_global 0.05 (gap +0.35, p=9.13e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.04 |
| goal_recog | 0.41 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.13 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.08 |
| goal_recog | 0.53 |
| insight_generic | 0.02 |
| insight_global | 0.04 |
| predicate_relax | 0.24 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.37 |
| goal_recog | 0.60 |
| insight_generic | 0.23 |
| insight_global | 0.26 |
| predicate_relax | 0.42 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.37 | 0.34 | 0.39 | 0.41 | 0.49 |
| ('GP', 'current') | 0.04 | 0.04 | 0.04 | 0.06 | 0.08 |
| ('GP', 'goal_recog') | 0.41 | 0.39 | 0.47 | 0.48 | 0.53 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.04 | 0.10 | 0.12 | 0.18 | 0.23 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.01 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 563.00 | 0.39 | 0.61 | 0.11 | 0.65 | 0.43 | 0.46 | 1.00 |
| current | 606.00 | 0.93 | 0.12 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| goal_recog | 797.00 | 0.55 | 0.50 | 0.27 | 0.43 | 0.56 | 0.38 | 1.00 |
| insight_generic | 797.00 | 1.00 | 0.00 | 0.21 | 0.00 | 0.37 | 0.01 | 1.00 |
| insight_global | 797.00 | 0.94 | 0.00 | 0.21 | 0.13 | 0.37 | 0.08 | 1.00 |
| predicate_relax | 606.00 | 0.75 | 0.22 | 0.19 | 0.24 | 0.87 | 0.17 | 1.00 |
| random | 797.00 | 0.99 | 0.01 | 0.83 | 0.01 | 0.83 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.34 | 0.51 |
| current | 0.06 | 0.06 | 0.88 |
| goal_recog | 0.16 | 0.29 | 0.55 |
| insight_generic | 0.00 | 0.48 | 0.51 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.07 | 0.10 | 0.83 |
| random | 0.00 | 0.04 | 0.95 |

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
    GP   NaN       161    0.565      0.816

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

