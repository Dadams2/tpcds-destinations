# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog_nopeers 0.88 vs best reference crowd 0.00 (gap +0.88, p=0.125); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| crowd | 0.00 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.75 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.83 |
| goal_recog_nopeers | 0.83 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| crowd | 0.17 |
| goal_recog | 0.68 |
| goal_recog_nopeers | 0.65 |
| insight_global | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.83 | 0.83 | 0.83 | 0.83 | 0.83 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.83 | 1.00 | 0.83 | 1.00 | 0.83 |
| ('GP', 'goal_recog_nopeers') | 1.00 | 1.00 | 0.83 | 1.00 | 0.83 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 28.00 | 0.00 | 1.00 | 0.04 | 1.00 | 0.23 | 0.93 | 0.88 |
| crowd | 34.00 | 1.00 | 0.00 | 0.32 | 0.00 | 0.32 | 0.00 | 0.82 |
| goal_recog | 34.00 | 0.31 | 0.75 | 0.51 | 0.77 | 0.70 | 0.82 | 0.88 |
| goal_recog_nopeers | 34.00 | 0.26 | 0.75 | 0.44 | 0.77 | 0.62 | 0.88 | 0.91 |
| insight_global | 34.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.38 | 0.00 | 0.84 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.51 | 0.24 | 0.26 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.39 | 0.22 | 0.38 |
| goal_recog_nopeers | 0.46 | 0.25 | 0.29 |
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
    GP   NaN       302    0.046      0.297

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

