# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory goal_recog_nopeers 0.79 vs best reference crowd 0.00 (gap +0.79, p=0.25); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| crowd | 0.00 |
| goal_recog | 0.33 |
| goal_recog_nopeers | 0.67 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.75 |
| insight_global | 0.25 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| crowd | 0.20 |
| goal_recog | 0.67 |
| goal_recog_nopeers | 0.77 |
| insight_global | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.75 | 0.75 | 1.00 | 1.00 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 |
| ('GP', 'goal_recog_nopeers') | 1.00 | 1.00 | 0.75 | 0.75 | 0.75 |
| ('GP', 'insight_global') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 15.00 | 0.00 | 1.00 | 0.42 | 1.00 | 0.43 | 0.93 | 0.79 |
| crowd | 16.00 | 1.00 | 0.00 | 0.13 | 0.00 | 0.13 | 0.00 | 0.46 |
| goal_recog | 16.00 | 0.83 | 0.00 | 0.69 | 0.00 | 0.77 | 0.50 | 0.99 |
| goal_recog_nopeers | 16.00 | 0.78 | 0.00 | 0.65 | 0.12 | 0.78 | 0.56 | 1.00 |
| insight_global | 16.00 | 1.00 | 0.00 | 0.44 | 0.00 | 0.88 | 0.00 | 0.88 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.61 | 0.20 | 0.19 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.35 | 0.49 | 0.16 |
| goal_recog_nopeers | 0.40 | 0.49 | 0.11 |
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
    GP   NaN       153    0.059      0.273

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

