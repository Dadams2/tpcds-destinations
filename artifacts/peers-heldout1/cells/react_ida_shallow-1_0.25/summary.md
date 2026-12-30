# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=19 sessions; best trajectory attention_belief 0.88 vs best reference insight_global 0.05 (gap +0.83, p=0.000106); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.79 |
| crowd | 0.00 |
| goal_recog | 0.53 |
| goal_recog_nopeers | 0.63 |
| insight_global | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.52 |
| goal_recog_nopeers | 0.62 |
| insight_global | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| crowd | 0.21 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.57 |
| insight_global | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.95 | 0.95 | 0.91 | 0.91 | 0.95 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.48 | 0.57 | 0.62 | 0.52 | 0.52 |
| ('GP', 'goal_recog_nopeers') | 0.71 | 0.76 | 0.67 | 0.62 | 0.62 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 82.00 | 0.09 | 1.00 | 0.10 | 0.93 | 0.52 | 0.88 | 0.94 |
| crowd | 84.00 | 1.00 | 0.00 | 0.10 | 0.00 | 0.37 | 0.00 | 1.00 |
| goal_recog | 84.00 | 0.48 | 0.52 | 0.52 | 0.57 | 0.73 | 0.59 | 0.99 |
| goal_recog_nopeers | 84.00 | 0.35 | 0.62 | 0.47 | 0.67 | 0.78 | 0.64 | 1.00 |
| insight_global | 84.00 | 0.99 | 0.00 | 0.17 | 0.02 | 0.61 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.33 | 0.43 | 0.23 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.19 | 0.41 | 0.40 |
| goal_recog_nopeers | 0.23 | 0.47 | 0.30 |
| insight_global | 0.00 | 0.79 | 0.21 |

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
    GP   NaN       153     0.17      0.445

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

