# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=75 sessions; best trajectory goal_recog 0.32 vs best reference insight_generic 0.05 (gap +0.27, p=1.58e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.03 |
| goal_recog | 0.45 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.07 |
| goal_recog | 0.58 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.30 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.42 |
| goal_recog | 0.65 |
| insight_generic | 0.28 |
| insight_global | 0.28 |
| predicate_relax | 0.45 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.22 | 0.24 | 0.29 | 0.38 | 0.51 |
| ('GP', 'current') | 0.03 | 0.03 | 0.03 | 0.06 | 0.07 |
| ('GP', 'goal_recog') | 0.24 | 0.26 | 0.40 | 0.50 | 0.58 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.03 | 0.11 | 0.12 | 0.23 | 0.28 |
| ('GP', 'random') | 0.00 | 0.02 | 0.01 | 0.02 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 323.00 | 0.28 | 0.84 | 0.07 | 0.76 | 0.39 | 0.50 | 0.98 |
| current | 327.00 | 0.89 | 0.05 | 1.00 | 0.13 | 1.00 | 0.13 | 1.00 |
| goal_recog | 579.00 | 0.49 | 0.62 | 0.12 | 0.47 | 0.42 | 0.34 | 1.00 |
| insight_generic | 579.00 | 0.95 | 0.07 | 0.17 | 0.03 | 0.38 | 0.05 | 1.00 |
| insight_global | 579.00 | 0.95 | 0.07 | 0.17 | 0.03 | 0.38 | 0.05 | 1.00 |
| predicate_relax | 327.00 | 0.51 | 0.56 | 0.19 | 0.45 | 0.43 | 0.33 | 1.00 |
| random | 579.00 | 0.97 | 0.02 | 0.85 | 0.03 | 0.85 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.31 | 0.51 |
| current | 0.13 | 0.01 | 0.86 |
| goal_recog | 0.17 | 0.39 | 0.45 |
| insight_generic | 0.01 | 0.51 | 0.48 |
| insight_global | 0.01 | 0.80 | 0.19 |
| predicate_relax | 0.16 | 0.07 | 0.77 |
| random | 0.01 | 0.02 | 0.97 |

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
    GP   NaN       161    0.559      0.746

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

