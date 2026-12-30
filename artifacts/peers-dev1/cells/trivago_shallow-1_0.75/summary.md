# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory attention_belief 0.97 vs best reference crowd 0.00 (gap +0.97, p=0.0625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.60 |
| goal_recog_nopeers | 0.80 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.88 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.72 |
| crowd | 0.22 |
| goal_recog | 0.46 |
| goal_recog_nopeers | 0.56 |
| insight_global | 0.20 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 1.00 | 0.88 | 1.00 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.88 | 0.88 | 0.75 | 0.75 | 0.75 |
| ('GP', 'goal_recog_nopeers') | 0.88 | 0.88 | 0.88 | 0.88 | 0.88 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 13.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.15 | 1.00 | 0.77 |
| crowd | 14.00 | 1.00 | 0.00 | 0.10 | 0.00 | 0.34 | 0.00 | 0.59 |
| goal_recog | 14.00 | 0.62 | 0.00 | 0.80 | 0.43 | 0.80 | 0.71 | 0.94 |
| goal_recog_nopeers | 14.00 | 0.03 | 1.00 | 0.75 | 1.00 | 0.76 | 0.93 | 0.90 |
| insight_global | 14.00 | 1.00 | 0.00 | 0.77 | 0.00 | 0.93 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.69 | 0.12 | 0.18 |
| crowd | 0.00 | 0.09 | 0.91 |
| goal_recog | 0.36 | 0.23 | 0.41 |
| goal_recog_nopeers | 0.40 | 0.47 | 0.13 |
| insight_global | 0.00 | 0.87 | 0.13 |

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
    GP   NaN       465    0.071      0.137

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

