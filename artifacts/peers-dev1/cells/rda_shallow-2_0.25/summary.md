# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=1 sessions; best trajectory goal_recog 0.71 vs best reference crowd 0.00 (gap +0.71, p=1); signal FAIL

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
| attention_belief | 0.33 |
| crowd | 0.00 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| crowd | 0.20 |
| goal_recog | 0.20 |
| goal_recog_nopeers | 0.20 |
| insight_global | 0.10 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.67 | 0.67 | 0.67 | 0.33 | 0.33 |
| ('GP', 'goal_recog_nopeers') | 0.67 | 0.67 | 0.67 | 0.33 | 0.33 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5.00 | 0.46 | 0.00 | 0.20 | 0.50 | 0.31 | 0.80 | 0.37 |
| crowd | 14.00 | 1.00 | 0.00 | 0.39 | 0.00 | 0.39 | 0.00 | 0.39 |
| goal_recog | 14.00 | 0.25 | 0.50 | 0.10 | 0.71 | 0.11 | 0.71 | 0.68 |
| goal_recog_nopeers | 14.00 | 0.62 | 0.00 | 0.56 | 0.43 | 0.63 | 0.71 | 0.73 |
| insight_global | 14.00 | 1.00 | 0.00 | 0.88 | 0.00 | 0.88 | 0.00 | 0.88 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.48 | 0.32 | 0.20 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.51 | 0.06 | 0.43 |
| goal_recog_nopeers | 0.54 | 0.06 | 0.40 |
| insight_global | 0.00 | 1.00 | 0.00 |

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
    GP   NaN       175    0.017      0.135

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

