# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=21 sessions; best trajectory goal_recog_nopeers 0.56 vs best reference crowd 0.00 (gap +0.56, p=0.000115); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| crowd | 0.00 |
| goal_recog | 0.43 |
| goal_recog_nopeers | 0.52 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| crowd | 0.00 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.58 |
| insight_global | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| crowd | 0.19 |
| goal_recog | 0.52 |
| goal_recog_nopeers | 0.60 |
| insight_global | 0.16 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.42 | 0.33 | 0.38 | 0.25 | 0.62 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.62 | 0.42 | 0.54 | 0.54 | 0.50 |
| ('GP', 'goal_recog_nopeers') | 0.67 | 0.54 | 0.62 | 0.58 | 0.54 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 193.00 | 0.51 | 0.65 | 0.15 | 0.48 | 0.38 | 0.33 | 0.97 |
| crowd | 363.00 | 1.00 | 0.00 | 0.25 | 0.00 | 0.43 | 0.00 | 0.86 |
| goal_recog | 363.00 | 0.52 | 0.61 | 0.12 | 0.37 | 0.44 | 0.36 | 0.99 |
| goal_recog_nopeers | 363.00 | 0.47 | 0.61 | 0.09 | 0.45 | 0.56 | 0.43 | 1.00 |
| insight_global | 363.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.58 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.41 | 0.46 |
| crowd | 0.00 | 0.05 | 0.95 |
| goal_recog | 0.12 | 0.29 | 0.59 |
| goal_recog_nopeers | 0.15 | 0.32 | 0.53 |
| insight_global | 0.00 | 0.97 | 0.03 |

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
    GP   NaN       175     0.16      0.309

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

