# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.00 vs best reference crowd 0.00 (gap +0.00, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| crowd | 0.00 |
| goal_recog | 0.00 |
| goal_recog_nopeers | 0.00 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| crowd | 0.00 |
| goal_recog | 0.29 |
| goal_recog_nopeers | 0.29 |
| insight_global | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| crowd | 0.37 |
| goal_recog | 0.57 |
| goal_recog_nopeers | 0.47 |
| insight_global | 0.43 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.14 | 0.14 | 0.29 | 0.29 | 0.29 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.14 | 0.14 | 0.29 | 0.29 | 0.29 |
| ('GP', 'goal_recog_nopeers') | 0.14 | 0.14 | 0.29 | 0.29 | 0.29 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1.00 | 1.00 | 0.00 | 0.24 | 0.00 | 0.24 | 0.00 | 0.24 |
| crowd | 4.00 | 1.00 | 0.00 | 0.19 | 0.00 | 0.51 | 0.00 | 0.79 |
| goal_recog | 4.00 | 1.00 | 0.00 | 0.93 | 0.00 | 0.96 | 0.00 | 0.96 |
| goal_recog_nopeers | 4.00 | 1.00 | 0.00 | 0.91 | 0.00 | 0.96 | 0.00 | 1.00 |
| insight_global | 4.00 | 1.00 | 0.00 | 0.21 | 0.00 | 0.21 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.00 | 0.60 | 0.40 |
| crowd | 0.00 | 0.10 | 0.90 |
| goal_recog | 0.00 | 0.15 | 0.85 |
| goal_recog_nopeers | 0.00 | 0.70 | 0.30 |
| insight_global | 0.00 | 0.90 | 0.10 |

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
    GP   NaN       313    0.022      0.153

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

