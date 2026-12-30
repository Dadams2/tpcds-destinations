# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.22 vs best reference crowd 0.00 (gap +0.22, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| crowd | 0.00 |
| goal_recog | 0.33 |
| goal_recog_nopeers | 0.33 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| crowd | 0.00 |
| goal_recog | 0.33 |
| goal_recog_nopeers | 0.33 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| crowd | 0.30 |
| goal_recog | 0.57 |
| goal_recog_nopeers | 0.60 |
| insight_global | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.33 | 0.33 | 0.33 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.33 | 0.33 | 0.33 |
| ('GP', 'goal_recog_nopeers') | 0.00 | 0.00 | 0.33 | 0.33 | 0.33 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 11.00 | 0.68 | 0.67 | 0.27 | 0.33 | 0.35 | 0.18 | 0.35 |
| crowd | 13.00 | 1.00 | 0.00 | 0.34 | 0.00 | 0.99 | 0.00 | 0.99 |
| goal_recog | 13.00 | 0.85 | 0.00 | 0.38 | 0.33 | 0.50 | 0.15 | 0.87 |
| goal_recog_nopeers | 13.00 | 0.88 | 0.00 | 0.28 | 0.17 | 0.53 | 0.15 | 1.00 |
| insight_global | 13.00 | 1.00 | 0.00 | 0.28 | 0.00 | 1.00 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.04 | 0.60 | 0.36 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.03 | 0.63 | 0.34 |
| goal_recog_nopeers | 0.03 | 0.65 | 0.32 |
| insight_global | 0.00 | 0.71 | 0.29 |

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
    GP   NaN       449    0.007      0.134

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

