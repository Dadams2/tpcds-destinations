# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory goal_recog 0.24 vs best reference crowd 0.00 (gap +0.24, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| crowd | 0.00 |
| goal_recog | 0.29 |
| goal_recog_nopeers | 0.29 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| crowd | 0.00 |
| goal_recog | 0.71 |
| goal_recog_nopeers | 0.71 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| crowd | 0.23 |
| goal_recog | 0.44 |
| goal_recog_nopeers | 0.49 |
| insight_global | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.14 | 0.29 | 0.14 | 0.14 | 0.57 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.14 | 0.14 | 0.29 | 0.29 | 0.71 |
| ('GP', 'goal_recog_nopeers') | 0.14 | 0.14 | 0.29 | 0.29 | 0.71 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 12.00 | 0.75 | 0.00 | 0.29 | 0.33 | 0.41 | 0.33 | 0.97 |
| crowd | 22.00 | 1.00 | 0.00 | 0.63 | 0.00 | 0.63 | 0.00 | 0.96 |
| goal_recog | 22.00 | 0.75 | 0.50 | 0.32 | 0.27 | 0.48 | 0.18 | 0.98 |
| goal_recog_nopeers | 22.00 | 0.74 | 0.50 | 0.20 | 0.36 | 0.41 | 0.18 | 1.00 |
| insight_global | 22.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.60 | 0.00 | 0.93 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.28 | 0.65 |
| crowd | 0.00 | 0.06 | 0.94 |
| goal_recog | 0.09 | 0.16 | 0.74 |
| goal_recog_nopeers | 0.11 | 0.46 | 0.43 |
| insight_global | 0.00 | 0.84 | 0.15 |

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
    GP   NaN       449    0.016      0.356

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

