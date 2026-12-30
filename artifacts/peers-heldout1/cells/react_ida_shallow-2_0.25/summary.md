# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory goal_recog 0.37 vs best reference crowd 0.00 (gap +0.37, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| crowd | 0.00 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 1.00 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| crowd | 0.13 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.63 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.25 | 0.25 | 0.75 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.25 | 0.25 | 0.50 | 0.75 | 1.00 |
| ('GP', 'goal_recog_nopeers') | 0.25 | 0.25 | 0.50 | 0.75 | 1.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 9.00 | 0.23 | 1.00 | 0.03 | 0.75 | 0.27 | 0.56 | 0.82 |
| crowd | 27.00 | 1.00 | 0.00 | 0.49 | 0.00 | 0.49 | 0.00 | 0.49 |
| goal_recog | 27.00 | 0.61 | 0.14 | 0.29 | 0.57 | 0.35 | 0.33 | 0.94 |
| goal_recog_nopeers | 27.00 | 0.43 | 0.71 | 0.23 | 0.64 | 0.39 | 0.33 | 1.00 |
| insight_global | 27.00 | 1.00 | 0.00 | 0.09 | 0.00 | 0.19 | 0.00 | 0.75 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.29 | 0.20 | 0.51 |
| crowd | 0.00 | 0.07 | 0.93 |
| goal_recog | 0.18 | 0.24 | 0.58 |
| goal_recog_nopeers | 0.18 | 0.32 | 0.50 |
| insight_global | 0.00 | 0.61 | 0.39 |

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
    GP   NaN       153    0.026       0.56

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

