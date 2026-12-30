# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=29 sessions; best trajectory goal_recog 0.30 vs best reference crowd 0.00 (gap +0.30, p=1.91e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| crowd | 0.00 |
| goal_recog | 0.52 |
| goal_recog_nopeers | 0.52 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| crowd | 0.00 |
| goal_recog | 0.55 |
| goal_recog_nopeers | 0.55 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| crowd | 0.31 |
| goal_recog | 0.72 |
| goal_recog_nopeers | 0.70 |
| insight_global | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.14 | 0.07 | 0.00 | 0.07 | 0.31 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.17 | 0.31 | 0.31 | 0.31 | 0.52 |
| ('GP', 'goal_recog_nopeers') | 0.14 | 0.28 | 0.28 | 0.31 | 0.55 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 275.00 | 0.51 | 0.61 | 0.25 | 0.54 | 0.38 | 0.29 | 0.99 |
| crowd | 759.00 | 1.00 | 0.00 | 0.11 | 0.00 | 0.49 | 0.00 | 0.91 |
| goal_recog | 759.00 | 0.45 | 0.75 | 0.25 | 0.52 | 0.54 | 0.34 | 1.00 |
| goal_recog_nopeers | 759.00 | 0.43 | 0.78 | 0.22 | 0.54 | 0.53 | 0.34 | 1.00 |
| insight_global | 759.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.48 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.32 | 0.57 |
| crowd | 0.00 | 0.06 | 0.94 |
| goal_recog | 0.16 | 0.24 | 0.60 |
| goal_recog_nopeers | 0.16 | 0.33 | 0.50 |
| insight_global | 0.00 | 0.75 | 0.25 |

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
    GP   NaN       449    0.065      0.297

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

