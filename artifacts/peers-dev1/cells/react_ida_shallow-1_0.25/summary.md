# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=21 sessions; best trajectory attention_belief 0.94 vs best reference insight_global 0.10 (gap +0.84, p=4.63e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| crowd | 0.00 |
| goal_recog | 0.48 |
| goal_recog_nopeers | 0.62 |
| insight_global | 0.10 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.54 |
| goal_recog_nopeers | 0.62 |
| insight_global | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| crowd | 0.26 |
| goal_recog | 0.58 |
| goal_recog_nopeers | 0.61 |
| insight_global | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.96 | 0.96 | 1.00 | 0.96 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.33 | 0.42 | 0.54 | 0.54 | 0.54 |
| ('GP', 'goal_recog_nopeers') | 0.46 | 0.54 | 0.67 | 0.62 | 0.67 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 98.00 | 0.07 | 0.96 | 0.18 | 0.96 | 0.35 | 0.96 | 0.97 |
| crowd | 98.00 | 1.00 | 0.00 | 0.60 | 0.00 | 0.60 | 0.00 | 1.00 |
| goal_recog | 98.00 | 0.31 | 0.79 | 0.29 | 0.69 | 0.63 | 0.57 | 1.00 |
| goal_recog_nopeers | 98.00 | 0.31 | 0.50 | 0.45 | 0.69 | 0.64 | 0.66 | 1.00 |
| insight_global | 98.00 | 0.79 | 0.25 | 0.19 | 0.29 | 0.41 | 0.16 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.49 | 0.22 | 0.29 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.17 | 0.38 | 0.45 |
| goal_recog_nopeers | 0.24 | 0.43 | 0.32 |
| insight_global | 0.03 | 0.82 | 0.14 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| attention_belief | 0.25 | 0.00 |  |  |  |
| attention_belief | 0.50 | 0.00 |  |  |  |
| attention_belief | 1.00 | 0.00 |  |  |  |
| crowd | 0.25 | 0.00 |  |  |  |
| crowd | 0.50 | 0.00 |  |  |  |
| crowd | 1.00 | 0.00 |  |  |  |
| goal_recog | 0.25 | 0.00 |  |  |  |
| goal_recog | 0.50 | 0.00 |  |  |  |
| goal_recog | 1.00 | 0.00 |  |  |  |
| goal_recog_nopeers | 0.25 | 0.00 |  |  |  |
| goal_recog_nopeers | 0.50 | 0.00 |  |  |  |
| goal_recog_nopeers | 1.00 | 0.00 |  |  |  |
| insight_global | 0.25 | 0.00 |  |  |  |
| insight_global | 0.50 | 0.00 |  |  |  |
| insight_global | 1.00 | 0.00 |  |  |  |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    GP   NaN       175    0.194      0.469

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

