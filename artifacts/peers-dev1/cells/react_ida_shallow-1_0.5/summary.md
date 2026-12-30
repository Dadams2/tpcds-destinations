# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=25 sessions; best trajectory attention_belief 0.93 vs best reference insight_global 0.16 (gap +0.77, p=1.76e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.84 |
| crowd | 0.04 |
| goal_recog | 0.56 |
| goal_recog_nopeers | 0.72 |
| insight_global | 0.16 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.97 |
| crowd | 0.03 |
| goal_recog | 0.63 |
| goal_recog_nopeers | 0.77 |
| insight_global | 0.13 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| crowd | 0.21 |
| goal_recog | 0.58 |
| goal_recog_nopeers | 0.69 |
| insight_global | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.97 | 0.97 | 1.00 | 0.97 | 0.97 |
| ('GP', 'crowd') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'goal_recog') | 0.53 | 0.60 | 0.63 | 0.67 | 0.63 |
| ('GP', 'goal_recog_nopeers') | 0.83 | 0.83 | 0.80 | 0.80 | 0.77 |
| ('GP', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 84.00 | 0.06 | 0.91 | 0.12 | 0.91 | 0.41 | 0.94 | 0.99 |
| crowd | 85.00 | 1.00 | 0.00 | 0.66 | 0.00 | 0.66 | 0.01 | 1.00 |
| goal_recog | 85.00 | 0.50 | 0.38 | 0.48 | 0.41 | 0.68 | 0.46 | 0.94 |
| goal_recog_nopeers | 85.00 | 0.49 | 0.38 | 0.49 | 0.62 | 0.68 | 0.67 | 0.97 |
| insight_global | 85.00 | 0.83 | 0.19 | 0.18 | 0.17 | 0.40 | 0.25 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.51 | 0.22 | 0.27 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.13 | 0.35 | 0.51 |
| goal_recog_nopeers | 0.32 | 0.41 | 0.28 |
| insight_global | 0.07 | 0.74 | 0.19 |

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
    GP   NaN       313    0.185      0.445

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

