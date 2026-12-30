# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory goal_recog 0.98 vs best reference crowd 0.00 (gap +0.98, p=0.0156); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 1.00 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.07 |
| goal_recog | 1.00 |
| goal_recog_nopeers | 1.00 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| crowd | 0.10 |
| goal_recog | 0.73 |
| goal_recog_nopeers | 0.77 |
| insight_global | 0.16 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.93 | 0.93 | 1.00 | 0.93 | 1.00 |
| ('GP', 'crowd') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 1.00 | 1.00 | 1.00 | 0.93 | 1.00 |
| ('GP', 'goal_recog_nopeers') | 1.00 | 1.00 | 1.00 | 0.93 | 1.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 14.00 | 0.01 | 1.00 | 0.42 | 1.00 | 0.49 | 0.93 | 0.86 |
| crowd | 15.00 | 1.00 | 0.00 | 0.27 | 0.00 | 0.27 | 0.00 | 0.99 |
| goal_recog | 15.00 | 0.15 | 0.75 | 0.74 | 0.88 | 0.75 | 0.93 | 0.92 |
| goal_recog_nopeers | 15.00 | 0.22 | 0.75 | 0.71 | 0.88 | 0.79 | 0.93 | 1.00 |
| insight_global | 15.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.78 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.26 | 0.51 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.23 | 0.19 | 0.59 |
| goal_recog_nopeers | 0.25 | 0.27 | 0.48 |
| insight_global | 0.00 | 0.64 | 0.36 |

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
    GP   NaN       465    0.056       0.29

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

