# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory attention_belief 0.38 vs best reference insight_global 0.50 (gap -0.12, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| crowd | 0.00 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.50 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| crowd | 0.00 |
| goal_recog | 0.33 |
| goal_recog_nopeers | 0.33 |
| insight_global | 0.33 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| crowd | 0.35 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.35 |
| insight_global | 0.65 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'goal_recog_nopeers') | 0.00 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'insight_global') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 4.00 | 0.06 | 1.00 | 0.05 | 1.00 | 0.06 | 0.75 | 0.11 |
| crowd | 5.00 | 1.00 | 0.00 | 0.41 | 0.00 | 0.76 | 0.00 | 0.76 |
| goal_recog | 5.00 | 0.50 | 0.00 | 0.91 | 0.50 | 0.94 | 0.60 | 0.97 |
| goal_recog_nopeers | 5.00 | 0.50 | 0.00 | 0.72 | 0.50 | 0.91 | 0.60 | 1.00 |
| insight_global | 5.00 | 0.04 | 1.00 | 0.65 | 1.00 | 0.65 | 0.80 | 0.72 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.60 | 0.25 | 0.15 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.48 | 0.20 | 0.32 |
| goal_recog_nopeers | 0.48 | 0.24 | 0.28 |
| insight_global | 0.16 | 0.84 | 0.00 |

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
    GP   NaN       302     0.01      0.139

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

