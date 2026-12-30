# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory attention_belief 1.00 vs best reference insight_global 0.25 (gap +0.75, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 1.00 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.25 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 1.00 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.20 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| crowd | 0.23 |
| goal_recog | 0.62 |
| goal_recog_nopeers | 0.62 |
| insight_global | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'goal_recog_nopeers') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_global') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 6.00 | 0.00 | 1.00 | 0.09 | 1.00 | 0.09 | 1.00 | 0.65 |
| crowd | 6.00 | 1.00 | 0.00 | 0.20 | 0.00 | 0.61 | 0.00 | 0.81 |
| goal_recog | 6.00 | 0.00 | 1.00 | 0.88 | 1.00 | 0.88 | 1.00 | 0.91 |
| goal_recog_nopeers | 6.00 | 0.00 | 1.00 | 0.88 | 1.00 | 0.88 | 1.00 | 0.92 |
| insight_global | 6.00 | 0.59 | 0.50 | 0.19 | 0.33 | 0.38 | 0.17 | 0.93 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.53 | 0.03 | 0.43 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.53 | 0.03 | 0.43 |
| goal_recog_nopeers | 0.53 | 0.03 | 0.43 |
| insight_global | 0.03 | 0.97 | 0.00 |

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
    GP   NaN       313    0.077      0.153

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

