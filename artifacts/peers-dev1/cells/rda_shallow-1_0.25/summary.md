# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.67 vs best reference insight_global 0.33 (gap +0.33, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| crowd | 0.00 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.33 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| crowd | 0.00 |
| goal_recog | 0.80 |
| goal_recog_nopeers | 0.80 |
| insight_global | 0.20 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| crowd | 0.20 |
| goal_recog | 0.37 |
| goal_recog_nopeers | 0.37 |
| insight_global | 0.77 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.60 | 0.60 | 0.80 | 0.80 | 0.80 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 |
| ('GP', 'goal_recog_nopeers') | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 |
| ('GP', 'insight_global') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 3.00 | 0.11 | 1.00 | 0.02 | 1.00 | 0.03 | 0.67 | 0.49 |
| crowd | 3.00 | 1.00 | 0.00 | 0.15 | 0.00 | 0.26 | 0.00 | 0.26 |
| goal_recog | 3.00 | 0.61 | 0.00 | 0.62 | 0.50 | 0.91 | 0.67 | 0.98 |
| goal_recog_nopeers | 3.00 | 0.61 | 0.00 | 0.57 | 0.50 | 0.88 | 0.67 | 0.98 |
| insight_global | 3.00 | 0.72 | 0.00 | 0.19 | 0.50 | 0.19 | 0.33 | 0.72 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.33 | 0.27 | 0.40 |
| crowd | 0.00 | 0.13 | 0.87 |
| goal_recog | 0.33 | 0.27 | 0.40 |
| goal_recog_nopeers | 0.33 | 0.27 | 0.40 |
| insight_global | 0.07 | 0.93 | 0.00 |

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
    GP   NaN       175    0.091      0.129

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

