# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog_nopeers 0.26 vs best reference crowd 0.00 (gap +0.26, p=0.00195); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| crowd | 0.00 |
| goal_recog | 0.55 |
| goal_recog_nopeers | 0.55 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| crowd | 0.00 |
| goal_recog | 0.64 |
| goal_recog_nopeers | 0.64 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| crowd | 0.24 |
| goal_recog | 0.45 |
| goal_recog_nopeers | 0.64 |
| insight_global | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.27 | 0.09 | 0.09 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.36 | 0.46 | 0.27 |
| ('GP', 'goal_recog_nopeers') | 0.00 | 0.00 | 0.36 | 0.55 | 0.36 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 213.00 | 0.72 | 0.32 | 0.23 | 0.28 | 0.50 | 0.14 | 0.98 |
| crowd | 437.00 | 1.00 | 0.00 | 0.45 | 0.00 | 0.58 | 0.00 | 0.98 |
| goal_recog | 437.00 | 0.70 | 0.39 | 0.32 | 0.22 | 0.48 | 0.18 | 1.00 |
| goal_recog_nopeers | 437.00 | 0.63 | 0.51 | 0.18 | 0.29 | 0.40 | 0.22 | 1.00 |
| insight_global | 437.00 | 1.00 | 0.00 | 0.27 | 0.00 | 0.58 | 0.00 | 0.79 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.33 | 0.60 |
| crowd | 0.00 | 0.02 | 0.98 |
| goal_recog | 0.06 | 0.20 | 0.74 |
| goal_recog_nopeers | 0.07 | 0.29 | 0.64 |
| insight_global | 0.00 | 0.75 | 0.25 |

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
    GP   NaN       175    0.063      0.291

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

