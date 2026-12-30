# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory attention_belief 0.70 vs best reference crowd 0.00 (gap +0.70, p=0.0625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| crowd | 0.00 |
| goal_recog | 0.83 |
| goal_recog_nopeers | 0.83 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.88 |
| crowd | 0.00 |
| goal_recog | 0.88 |
| goal_recog_nopeers | 0.88 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| crowd | 0.20 |
| goal_recog | 0.83 |
| goal_recog_nopeers | 0.83 |
| insight_global | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.75 | 0.75 | 0.75 | 0.75 | 0.88 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.88 | 0.75 | 0.75 | 0.75 | 0.75 |
| ('GP', 'goal_recog_nopeers') | 0.88 | 0.75 | 0.75 | 0.75 | 0.75 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 29.00 | 0.62 | 0.29 | 0.22 | 0.21 | 0.23 | 0.45 | 0.78 |
| crowd | 41.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.53 | 0.00 | 0.91 |
| goal_recog | 41.00 | 0.90 | 0.10 | 0.11 | 0.05 | 0.11 | 0.32 | 0.99 |
| goal_recog_nopeers | 41.00 | 0.90 | 0.10 | 0.07 | 0.05 | 0.07 | 0.32 | 1.00 |
| insight_global | 41.00 | 1.00 | 0.00 | 0.57 | 0.00 | 1.00 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.35 | 0.43 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.15 | 0.36 | 0.49 |
| goal_recog_nopeers | 0.15 | 0.38 | 0.47 |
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
    GP   NaN       313    0.054      0.252

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

