# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory attention_belief 0.18 vs best reference crowd 0.00 (gap +0.18, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.86 |
| goal_recog_nopeers | 0.86 |
| insight_global | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.90 |
| crowd | 0.20 |
| goal_recog | 0.55 |
| goal_recog_nopeers | 0.55 |
| insight_global | 0.20 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.86 | 0.71 | 0.71 | 0.71 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.86 | 0.71 | 0.71 | 0.71 | 0.86 |
| ('GP', 'goal_recog_nopeers') | 0.86 | 0.71 | 0.71 | 0.71 | 0.86 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 9.00 | 0.56 | 0.50 | 0.21 | 0.50 | 0.27 | 0.33 | 0.79 |
| crowd | 16.00 | 1.00 | 0.00 | 0.19 | 0.00 | 0.19 | 0.00 | 0.56 |
| goal_recog | 16.00 | 0.96 | 0.00 | 0.17 | 0.00 | 0.30 | 0.12 | 0.92 |
| goal_recog_nopeers | 16.00 | 0.96 | 0.00 | 0.03 | 0.00 | 0.13 | 0.12 | 0.95 |
| insight_global | 16.00 | 1.00 | 0.00 | 0.23 | 0.00 | 0.23 | 0.00 | 0.74 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.58 | 0.36 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.03 | 0.40 | 0.57 |
| goal_recog_nopeers | 0.03 | 0.40 | 0.57 |
| insight_global | 0.00 | 0.78 | 0.23 |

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
    GP   NaN       153    0.085      0.143

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

