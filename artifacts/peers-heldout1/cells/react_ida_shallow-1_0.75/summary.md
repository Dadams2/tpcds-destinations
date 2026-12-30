# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=37 sessions; best trajectory attention_belief 0.88 vs best reference crowd 0.05 (gap +0.82, p=1.19e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.84 |
| crowd | 0.05 |
| goal_recog | 0.46 |
| goal_recog_nopeers | 0.57 |
| insight_global | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.04 |
| goal_recog | 0.51 |
| goal_recog_nopeers | 0.64 |
| insight_global | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.72 |
| crowd | 0.22 |
| goal_recog | 0.61 |
| goal_recog_nopeers | 0.66 |
| insight_global | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.92 | 0.89 | 0.98 | 0.92 | 0.98 |
| ('GP', 'crowd') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.40 | 0.51 | 0.55 | 0.51 | 0.51 |
| ('GP', 'goal_recog_nopeers') | 0.70 | 0.72 | 0.70 | 0.64 | 0.64 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 188.00 | 0.15 | 0.87 | 0.19 | 0.81 | 0.42 | 0.85 | 0.97 |
| crowd | 190.00 | 1.00 | 0.00 | 0.35 | 0.00 | 0.73 | 0.01 | 1.00 |
| goal_recog | 190.00 | 0.31 | 0.85 | 0.25 | 0.63 | 0.58 | 0.52 | 1.00 |
| goal_recog_nopeers | 190.00 | 0.35 | 0.79 | 0.33 | 0.54 | 0.61 | 0.60 | 1.00 |
| insight_global | 190.00 | 0.98 | 0.00 | 0.33 | 0.00 | 0.56 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.36 | 0.21 | 0.43 |
| crowd | 0.00 | 0.08 | 0.91 |
| goal_recog | 0.18 | 0.41 | 0.42 |
| goal_recog_nopeers | 0.24 | 0.44 | 0.32 |
| insight_global | 0.01 | 0.83 | 0.16 |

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
    GP   NaN       449    0.196      0.456

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

