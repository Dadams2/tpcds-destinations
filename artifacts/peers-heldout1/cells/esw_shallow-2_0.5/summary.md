# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=13 sessions; best trajectory goal_recog_nopeers 0.42 vs best reference insight_global 0.23 (gap +0.19, p=0.147); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| crowd | 0.00 |
| goal_recog | 0.54 |
| goal_recog_nopeers | 0.54 |
| insight_global | 0.23 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| crowd | 0.00 |
| goal_recog | 0.62 |
| goal_recog_nopeers | 0.62 |
| insight_global | 0.23 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| crowd | 0.31 |
| goal_recog | 0.79 |
| goal_recog_nopeers | 0.81 |
| insight_global | 0.43 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.15 | 0.08 | 0.15 | 0.23 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.08 | 0.15 | 0.54 | 0.39 | 0.54 |
| ('GP', 'goal_recog_nopeers') | 0.15 | 0.23 | 0.69 | 0.46 | 0.61 |
| ('GP', 'insight_global') | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 138.00 | 0.34 | 0.79 | 0.16 | 0.65 | 0.34 | 0.36 | 1.00 |
| crowd | 428.00 | 1.00 | 0.00 | 0.20 | 0.00 | 0.38 | 0.00 | 0.84 |
| goal_recog | 428.00 | 0.51 | 0.60 | 0.21 | 0.53 | 0.48 | 0.33 | 0.99 |
| goal_recog_nopeers | 428.00 | 0.36 | 0.79 | 0.17 | 0.66 | 0.46 | 0.41 | 1.00 |
| insight_global | 428.00 | 0.70 | 0.40 | 0.12 | 0.35 | 0.42 | 0.33 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.46 | 0.39 |
| crowd | 0.00 | 0.05 | 0.95 |
| goal_recog | 0.16 | 0.39 | 0.46 |
| goal_recog_nopeers | 0.19 | 0.50 | 0.31 |
| insight_global | 0.07 | 0.71 | 0.23 |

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
    GP   NaN       302    0.043      0.281

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

