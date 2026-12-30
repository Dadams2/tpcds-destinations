# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=1 sessions; best trajectory attention_belief 0.00 vs best reference crowd 0.00 (gap +0.00, p=1); signal FAIL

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
| attention_belief | 0.67 |
| crowd | 0.00 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.67 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.10 |
| crowd | 0.10 |
| goal_recog | 0.10 |
| goal_recog_nopeers | 0.10 |
| insight_global | 0.10 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'goal_recog_nopeers') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'insight_global') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2.00 | 1.00 | 0.00 | 0.25 | 0.00 | 0.25 | 0.00 | 0.29 |
| crowd | 2.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.37 | 0.00 | 0.37 |
| goal_recog | 2.00 | 1.00 | 0.00 | 0.23 | 0.00 | 0.23 | 0.00 | 0.37 |
| goal_recog_nopeers | 2.00 | 1.00 | 0.00 | 0.18 | 0.00 | 0.18 | 0.00 | 0.28 |
| insight_global | 2.00 | 1.00 | 0.00 | 0.18 | 0.00 | 0.18 | 0.00 | 0.18 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.00 | 0.00 | 1.00 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.00 | 0.00 | 1.00 |
| goal_recog_nopeers | 0.00 | 0.00 | 1.00 |
| insight_global | 0.00 | 0.60 | 0.40 |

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
    GP   NaN       153    0.111      0.178

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

