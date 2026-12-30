# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=10 sessions; best trajectory attention_belief 0.72 vs best reference crowd 0.00 (gap +0.72, p=0.00391); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.90 |
| crowd | 0.00 |
| goal_recog | 0.70 |
| goal_recog_nopeers | 0.70 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.80 |
| goal_recog_nopeers | 0.80 |
| insight_global | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| crowd | 0.20 |
| goal_recog | 0.68 |
| goal_recog_nopeers | 0.68 |
| insight_global | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.87 | 0.73 | 0.80 | 0.80 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.80 | 0.73 | 0.80 | 0.80 | 0.80 |
| ('GP', 'goal_recog_nopeers') | 0.80 | 0.73 | 0.80 | 0.80 | 0.80 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 52.00 | 0.55 | 0.23 | 0.21 | 0.58 | 0.47 | 0.50 | 0.90 |
| crowd | 57.00 | 1.00 | 0.00 | 0.32 | 0.00 | 0.47 | 0.00 | 1.00 |
| goal_recog | 57.00 | 0.90 | 0.00 | 0.33 | 0.07 | 0.45 | 0.37 | 0.99 |
| goal_recog_nopeers | 57.00 | 0.89 | 0.00 | 0.29 | 0.07 | 0.38 | 0.37 | 1.00 |
| insight_global | 57.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.60 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.35 | 0.45 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.14 | 0.50 | 0.35 |
| goal_recog_nopeers | 0.15 | 0.51 | 0.34 |
| insight_global | 0.00 | 0.81 | 0.19 |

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
    GP   NaN       449    0.062      0.306

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

