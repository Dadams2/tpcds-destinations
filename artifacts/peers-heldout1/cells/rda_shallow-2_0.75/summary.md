# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog 0.12 vs best reference crowd 0.00 (gap +0.12, p=1); signal FAIL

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
| attention_belief | 0.20 |
| crowd | 0.00 |
| goal_recog | 0.00 |
| goal_recog_nopeers | 0.20 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| crowd | 0.45 |
| goal_recog | 0.35 |
| goal_recog_nopeers | 0.28 |
| insight_global | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.00 | 0.00 | 0.00 | 0.20 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.20 | 0.20 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog_nopeers') | 0.20 | 0.20 | 0.00 | 0.00 | 0.20 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 6.00 | 0.59 | 0.50 | 0.32 | 0.33 | 0.78 | 0.17 | 0.95 |
| crowd | 12.00 | 1.00 | 0.00 | 0.29 | 0.00 | 0.29 | 0.00 | 0.29 |
| goal_recog | 12.00 | 0.85 | 0.00 | 0.53 | 0.33 | 0.71 | 0.17 | 0.98 |
| goal_recog_nopeers | 12.00 | 0.88 | 0.00 | 0.51 | 0.17 | 0.74 | 0.17 | 1.00 |
| insight_global | 12.00 | 1.00 | 0.00 | 0.65 | 0.00 | 0.65 | 0.00 | 0.74 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.03 | 0.37 | 0.60 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.03 | 0.47 | 0.50 |
| goal_recog_nopeers | 0.03 | 0.48 | 0.48 |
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
    GP   NaN       449    0.011      0.145

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

