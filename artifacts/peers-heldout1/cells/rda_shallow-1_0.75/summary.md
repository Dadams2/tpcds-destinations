# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory goal_recog_nopeers 1.00 vs best reference insight_global 0.33 (gap +0.67, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| crowd | 0.00 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.33 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| crowd | 0.00 |
| goal_recog | 1.00 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.17 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| crowd | 0.23 |
| goal_recog | 0.57 |
| goal_recog_nopeers | 0.77 |
| insight_global | 0.50 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.67 | 0.67 | 0.83 | 0.83 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.83 | 0.83 | 0.83 | 1.00 | 1.00 |
| ('GP', 'goal_recog_nopeers') | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_global') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1.00 | 0.00 | 1.00 | 0.11 | 1.00 | 0.11 | 1.00 | 0.11 |
| crowd | 5.00 | 1.00 | 0.00 | 0.03 | 0.00 | 0.03 | 0.00 | 0.33 |
| goal_recog | 5.00 | 0.25 | 1.00 | 0.22 | 1.00 | 0.95 | 0.60 | 0.99 |
| goal_recog_nopeers | 5.00 | 0.00 | 1.00 | 0.17 | 1.00 | 0.92 | 1.00 | 0.98 |
| insight_global | 5.00 | 0.29 | 1.00 | 0.58 | 1.00 | 0.58 | 0.40 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.20 | 0.60 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.32 | 0.16 | 0.52 |
| goal_recog_nopeers | 0.40 | 0.24 | 0.36 |
| insight_global | 0.08 | 0.84 | 0.08 |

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
    GP   NaN       449    0.111      0.178

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

