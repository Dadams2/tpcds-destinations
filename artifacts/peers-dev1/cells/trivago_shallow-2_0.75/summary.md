# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.53 vs best reference crowd 0.00 (gap +0.53, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| crowd | 0.00 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| crowd | 0.00 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| crowd | 0.17 |
| goal_recog | 0.77 |
| goal_recog_nopeers | 0.77 |
| insight_global | 0.13 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.33 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'goal_recog_nopeers') | 0.33 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 10.00 | 0.12 | 1.00 | 0.11 | 0.80 | 0.11 | 0.70 | 0.95 |
| crowd | 13.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.98 | 0.00 | 0.98 |
| goal_recog | 13.00 | 0.17 | 1.00 | 0.59 | 1.00 | 0.59 | 0.54 | 0.94 |
| goal_recog_nopeers | 13.00 | 0.17 | 1.00 | 0.45 | 1.00 | 0.45 | 0.54 | 1.00 |
| insight_global | 13.00 | 1.00 | 0.00 | 0.34 | 0.00 | 0.34 | 0.00 | 0.92 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.50 | 0.20 | 0.30 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.41 | 0.11 | 0.48 |
| goal_recog_nopeers | 0.41 | 0.25 | 0.34 |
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
    GP   NaN       465    0.006      0.128

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

