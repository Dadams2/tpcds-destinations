# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory attention_belief 0.47 vs best reference crowd 0.00 (gap +0.47, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| crowd | 0.00 |
| goal_recog | 0.40 |
| goal_recog_nopeers | 0.40 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| crowd | 0.00 |
| goal_recog | 0.57 |
| goal_recog_nopeers | 0.57 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| crowd | 0.24 |
| goal_recog | 0.52 |
| goal_recog_nopeers | 0.52 |
| insight_global | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.71 | 0.71 | 0.57 | 0.71 | 0.86 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.71 | 0.71 | 0.57 | 0.57 | 0.57 |
| ('GP', 'goal_recog_nopeers') | 0.71 | 0.71 | 0.57 | 0.57 | 0.57 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 13.00 | 0.46 | 0.33 | 0.23 | 0.67 | 0.23 | 0.61 | 0.78 |
| crowd | 18.00 | 1.00 | 0.00 | 0.21 | 0.00 | 0.36 | 0.00 | 0.93 |
| goal_recog | 18.00 | 0.85 | 0.00 | 0.28 | 0.11 | 0.66 | 0.44 | 0.94 |
| goal_recog_nopeers | 18.00 | 0.82 | 0.00 | 0.14 | 0.11 | 0.54 | 0.44 | 0.95 |
| insight_global | 18.00 | 1.00 | 0.00 | 0.13 | 0.00 | 0.13 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.34 | 0.31 | 0.35 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.24 | 0.21 | 0.54 |
| goal_recog_nopeers | 0.24 | 0.21 | 0.54 |
| insight_global | 0.00 | 0.59 | 0.41 |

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
    GP   NaN       449    0.038      0.085

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

