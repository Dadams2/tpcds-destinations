# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog 0.18 vs best reference insight_global 0.25 (gap -0.07, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| crowd | 0.00 |
| goal_recog | 0.25 |
| goal_recog_nopeers | 0.25 |
| insight_global | 0.25 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| crowd | 0.00 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.75 |
| insight_global | 0.25 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| crowd | 0.15 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.53 |
| insight_global | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.25 | 0.00 | 0.25 | 0.50 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.25 | 0.25 | 0.25 | 0.75 |
| ('GP', 'goal_recog_nopeers') | 0.00 | 0.25 | 0.25 | 0.25 | 0.75 |
| ('GP', 'insight_global') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 35.00 | 0.81 | 0.22 | 0.33 | 0.28 | 0.56 | 0.14 | 0.96 |
| crowd | 75.00 | 1.00 | 0.00 | 0.04 | 0.00 | 0.49 | 0.00 | 0.68 |
| goal_recog | 75.00 | 0.48 | 0.63 | 0.39 | 0.45 | 0.73 | 0.24 | 0.99 |
| goal_recog_nopeers | 75.00 | 0.48 | 0.63 | 0.30 | 0.45 | 0.69 | 0.24 | 1.00 |
| insight_global | 75.00 | 0.94 | 0.00 | 0.20 | 0.03 | 0.62 | 0.09 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.03 | 0.45 | 0.53 |
| crowd | 0.00 | 0.04 | 0.96 |
| goal_recog | 0.08 | 0.41 | 0.51 |
| goal_recog_nopeers | 0.08 | 0.48 | 0.44 |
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
    GP   NaN       153    0.026      0.306

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

