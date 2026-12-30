# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=5 sessions; best trajectory goal_recog_nopeers 0.57 vs best reference crowd 0.00 (gap +0.57, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| crowd | 0.00 |
| goal_recog | 0.40 |
| goal_recog_nopeers | 0.60 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| crowd | 0.00 |
| goal_recog | 0.40 |
| goal_recog_nopeers | 0.60 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| crowd | 0.36 |
| goal_recog | 0.60 |
| goal_recog_nopeers | 0.58 |
| insight_global | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.60 | 0.40 | 0.40 | 0.40 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.20 | 0.40 | 0.40 | 0.40 | 0.40 |
| ('GP', 'goal_recog_nopeers') | 0.40 | 0.60 | 0.60 | 0.60 | 0.60 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 9.00 | 0.08 | 1.00 | 0.00 | 1.00 | 0.17 | 0.67 | 0.28 |
| crowd | 22.00 | 1.00 | 0.00 | 0.02 | 0.00 | 0.42 | 0.00 | 0.78 |
| goal_recog | 22.00 | 0.35 | 0.67 | 0.28 | 0.73 | 0.68 | 0.36 | 0.86 |
| goal_recog_nopeers | 22.00 | 0.20 | 1.00 | 0.24 | 0.91 | 1.00 | 0.46 | 1.00 |
| insight_global | 22.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.78 | 0.00 | 0.89 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.31 | 0.42 |
| crowd | 0.00 | 0.02 | 0.98 |
| goal_recog | 0.26 | 0.04 | 0.69 |
| goal_recog_nopeers | 0.28 | 0.17 | 0.55 |
| insight_global | 0.00 | 0.89 | 0.11 |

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
    GP   NaN       465    0.011      0.409

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

