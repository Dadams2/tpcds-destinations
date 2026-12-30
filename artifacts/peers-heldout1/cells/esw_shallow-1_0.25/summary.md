# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory goal_recog_nopeers 0.37 vs best reference crowd 0.00 (gap +0.37, p=0.00097); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| crowd | 0.00 |
| goal_recog | 0.41 |
| goal_recog_nopeers | 0.47 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| crowd | 0.00 |
| goal_recog | 0.44 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| crowd | 0.17 |
| goal_recog | 0.57 |
| goal_recog_nopeers | 0.59 |
| insight_global | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.22 | 0.33 | 0.28 | 0.56 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.44 | 0.22 | 0.22 | 0.33 | 0.44 |
| ('GP', 'goal_recog_nopeers') | 0.61 | 0.28 | 0.28 | 0.39 | 0.50 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 151.00 | 0.53 | 0.58 | 0.33 | 0.54 | 0.48 | 0.30 | 0.98 |
| crowd | 313.00 | 1.00 | 0.00 | 0.34 | 0.00 | 0.34 | 0.00 | 0.96 |
| goal_recog | 313.00 | 0.55 | 0.51 | 0.32 | 0.39 | 0.61 | 0.29 | 1.00 |
| goal_recog_nopeers | 313.00 | 0.52 | 0.50 | 0.24 | 0.38 | 0.65 | 0.35 | 1.00 |
| insight_global | 313.00 | 1.00 | 0.00 | 0.20 | 0.00 | 0.30 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.46 | 0.42 |
| crowd | 0.00 | 0.09 | 0.91 |
| goal_recog | 0.11 | 0.37 | 0.52 |
| goal_recog_nopeers | 0.15 | 0.44 | 0.42 |
| insight_global | 0.00 | 0.74 | 0.26 |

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
    GP   NaN       153    0.131      0.315

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

