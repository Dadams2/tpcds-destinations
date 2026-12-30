# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory attention_belief 0.85 vs best reference insight_global 0.25 (gap +0.60, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| crowd | 0.00 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.25 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| crowd | 0.00 |
| goal_recog | 0.71 |
| goal_recog_nopeers | 0.71 |
| insight_global | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| crowd | 0.28 |
| goal_recog | 0.62 |
| goal_recog_nopeers | 0.62 |
| insight_global | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 0.86 | 0.86 | 0.86 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 0.86 | 0.71 | 0.71 |
| ('GP', 'goal_recog_nopeers') | 1.00 | 1.00 | 0.86 | 0.71 | 0.71 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 11.00 | 0.05 | 1.00 | 0.04 | 1.00 | 0.29 | 0.73 | 0.98 |
| crowd | 11.00 | 1.00 | 0.00 | 0.45 | 0.00 | 0.45 | 0.00 | 0.99 |
| goal_recog | 11.00 | 0.70 | 0.00 | 0.79 | 0.33 | 0.88 | 0.64 | 0.93 |
| goal_recog_nopeers | 11.00 | 0.70 | 0.00 | 0.69 | 0.33 | 0.87 | 0.64 | 0.92 |
| insight_global | 11.00 | 0.72 | 0.33 | 0.24 | 0.17 | 0.58 | 0.09 | 0.81 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.51 | 0.07 | 0.42 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.46 | 0.11 | 0.44 |
| goal_recog_nopeers | 0.46 | 0.11 | 0.44 |
| insight_global | 0.02 | 0.76 | 0.22 |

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
    GP   NaN       302     0.06      0.124

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

