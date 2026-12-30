# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=53 sessions; best trajectory attention_belief 0.37 vs best reference insight_global 0.11 (gap +0.26, p=0.00012); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.09 |
| goal_recog | 0.13 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.17 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.05 |
| goal_recog | 0.15 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.12 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.36 |
| goal_recog | 0.34 |
| insight_generic | 0.29 |
| insight_global | 0.32 |
| predicate_relax | 0.40 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.47 | 0.48 | 0.42 | 0.40 | 0.35 |
| ('GP', 'current') | 0.08 | 0.05 | 0.08 | 0.10 | 0.07 |
| ('GP', 'goal_recog') | 0.25 | 0.33 | 0.33 | 0.22 | 0.15 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.07 | 0.05 | 0.08 | 0.12 | 0.15 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 339.00 | 0.54 | 0.55 | 0.18 | 0.41 | 0.32 | 0.35 | 1.00 |
| current | 361.00 | 0.89 | 0.09 | 1.00 | 0.12 | 1.00 | 0.09 | 1.00 |
| goal_recog | 470.00 | 0.79 | 0.18 | 0.35 | 0.17 | 0.69 | 0.19 | 1.00 |
| insight_generic | 470.00 | 0.95 | 0.04 | 0.30 | 0.04 | 0.52 | 0.05 | 1.00 |
| insight_global | 470.00 | 0.94 | 0.04 | 0.30 | 0.06 | 0.52 | 0.08 | 1.00 |
| predicate_relax | 361.00 | 0.87 | 0.14 | 0.22 | 0.10 | 0.43 | 0.12 | 1.00 |
| random | 470.00 | 0.99 | 0.01 | 0.79 | 0.01 | 0.79 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.42 | 0.43 |
| current | 0.09 | 0.02 | 0.89 |
| goal_recog | 0.09 | 0.35 | 0.56 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.02 | 0.77 | 0.21 |
| predicate_relax | 0.04 | 0.13 | 0.83 |
| random | 0.00 | 0.03 | 0.96 |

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
    GP   NaN       161    0.453      0.342

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

