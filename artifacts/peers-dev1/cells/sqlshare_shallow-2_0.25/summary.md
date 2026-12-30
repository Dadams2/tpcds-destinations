# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog 0.48 vs best reference crowd 0.00 (gap +0.48, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| crowd | 0.00 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.75 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| crowd | 0.00 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.75 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| crowd | 0.10 |
| goal_recog | 0.90 |
| goal_recog_nopeers | 0.90 |
| insight_global | 0.15 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.50 | 0.50 | 0.25 | 0.25 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.25 | 0.50 | 0.50 | 0.50 | 0.75 |
| ('GP', 'goal_recog_nopeers') | 0.25 | 0.50 | 0.50 | 0.50 | 0.75 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 17.00 | 0.37 | 1.00 | 0.33 | 0.62 | 0.69 | 0.29 | 0.87 |
| crowd | 39.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.28 | 0.00 | 0.95 |
| goal_recog | 39.00 | 0.36 | 1.00 | 0.32 | 0.60 | 0.58 | 0.31 | 0.94 |
| goal_recog_nopeers | 39.00 | 0.36 | 1.00 | 0.23 | 0.60 | 0.59 | 0.31 | 1.00 |
| insight_global | 39.00 | 1.00 | 0.00 | 0.33 | 0.00 | 0.82 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.13 | 0.72 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.27 | 0.02 | 0.71 |
| goal_recog_nopeers | 0.27 | 0.39 | 0.34 |
| insight_global | 0.00 | 0.96 | 0.04 |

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
    GP   NaN       175    0.023      0.378

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

