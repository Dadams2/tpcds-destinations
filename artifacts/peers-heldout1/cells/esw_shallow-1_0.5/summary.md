# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=33 sessions; best trajectory goal_recog_nopeers 0.46 vs best reference insight_global 0.03 (gap +0.43, p=3.16e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.15 |
| crowd | 0.00 |
| goal_recog | 0.36 |
| goal_recog_nopeers | 0.42 |
| insight_global | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.89 |
| crowd | 0.00 |
| goal_recog | 0.49 |
| goal_recog_nopeers | 0.54 |
| insight_global | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| crowd | 0.25 |
| goal_recog | 0.53 |
| goal_recog_nopeers | 0.60 |
| insight_global | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.29 | 0.29 | 0.23 | 0.57 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.46 | 0.37 | 0.40 | 0.37 | 0.43 |
| ('GP', 'goal_recog_nopeers') | 0.63 | 0.46 | 0.46 | 0.43 | 0.49 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 360.00 | 0.56 | 0.51 | 0.13 | 0.50 | 0.44 | 0.29 | 1.00 |
| crowd | 758.00 | 1.00 | 0.00 | 0.36 | 0.00 | 0.44 | 0.00 | 0.89 |
| goal_recog | 758.00 | 0.53 | 0.54 | 0.20 | 0.43 | 0.45 | 0.38 | 1.00 |
| goal_recog_nopeers | 758.00 | 0.49 | 0.57 | 0.14 | 0.44 | 0.35 | 0.42 | 1.00 |
| insight_global | 758.00 | 0.93 | 0.00 | 0.23 | 0.10 | 0.42 | 0.10 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.40 | 0.48 |
| crowd | 0.00 | 0.11 | 0.89 |
| goal_recog | 0.17 | 0.36 | 0.47 |
| goal_recog_nopeers | 0.20 | 0.40 | 0.40 |
| insight_global | 0.02 | 0.75 | 0.23 |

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
    GP   NaN       302    0.142      0.301

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

