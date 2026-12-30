# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=52 sessions; best trajectory goal_recog_nopeers 0.40 vs best reference insight_global 0.08 (gap +0.32, p=7.58e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| crowd | 0.00 |
| goal_recog | 0.46 |
| goal_recog_nopeers | 0.48 |
| insight_global | 0.08 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.84 |
| crowd | 0.00 |
| goal_recog | 0.52 |
| goal_recog_nopeers | 0.54 |
| insight_global | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| crowd | 0.24 |
| goal_recog | 0.57 |
| goal_recog_nopeers | 0.59 |
| insight_global | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.46 | 0.29 | 0.30 | 0.25 | 0.59 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.45 | 0.36 | 0.36 | 0.43 | 0.45 |
| ('GP', 'goal_recog_nopeers') | 0.55 | 0.41 | 0.38 | 0.45 | 0.46 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 429.00 | 0.36 | 0.77 | 0.16 | 0.66 | 0.37 | 0.42 | 1.00 |
| crowd | 943.00 | 1.00 | 0.00 | 0.25 | 0.00 | 0.43 | 0.00 | 0.96 |
| goal_recog | 943.00 | 0.50 | 0.67 | 0.23 | 0.51 | 0.56 | 0.40 | 1.00 |
| goal_recog_nopeers | 943.00 | 0.45 | 0.75 | 0.27 | 0.54 | 0.55 | 0.46 | 1.00 |
| insight_global | 943.00 | 0.96 | 0.00 | 0.22 | 0.05 | 0.58 | 0.09 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.32 | 0.52 |
| crowd | 0.00 | 0.13 | 0.87 |
| goal_recog | 0.15 | 0.29 | 0.56 |
| goal_recog_nopeers | 0.18 | 0.36 | 0.46 |
| insight_global | 0.02 | 0.79 | 0.19 |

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
    GP   NaN       449    0.154      0.303

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

