# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory goal_recog 1.00 vs best reference insight_global 0.33 (gap +0.67, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 1.00 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.33 |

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
| attention_belief | 0.83 |
| crowd | 0.30 |
| goal_recog | 0.93 |
| goal_recog_nopeers | 0.93 |
| insight_global | 0.57 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.80 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'goal_recog_nopeers') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_global') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.60 |
| crowd | 6.00 | 1.00 | 0.00 | 0.46 | 0.00 | 0.99 | 0.00 | 0.99 |
| goal_recog | 6.00 | 0.00 | 1.00 | 0.88 | 1.00 | 0.88 | 1.00 | 0.99 |
| goal_recog_nopeers | 6.00 | 0.00 | 1.00 | 0.85 | 1.00 | 0.85 | 1.00 | 1.00 |
| insight_global | 6.00 | 0.44 | 0.50 | 0.61 | 0.67 | 0.61 | 0.67 | 0.69 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.56 | 0.20 | 0.24 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.57 | 0.10 | 0.33 |
| goal_recog_nopeers | 0.60 | 0.10 | 0.30 |
| insight_global | 0.13 | 0.77 | 0.10 |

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
    GP   NaN       302    0.123      0.169

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

