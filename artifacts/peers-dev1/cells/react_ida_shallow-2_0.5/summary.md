# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory goal_recog_nopeers 0.39 vs best reference insight_global 0.33 (gap +0.06, p=0.688); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| crowd | 0.00 |
| goal_recog | 0.17 |
| goal_recog_nopeers | 0.17 |
| insight_global | 0.33 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| crowd | 0.00 |
| goal_recog | 0.33 |
| goal_recog_nopeers | 0.33 |
| insight_global | 0.33 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| crowd | 0.13 |
| goal_recog | 0.47 |
| goal_recog_nopeers | 0.47 |
| insight_global | 0.43 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.33 | 0.33 | 0.50 | 0.50 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.33 | 0.33 | 0.17 | 0.33 | 0.33 |
| ('GP', 'goal_recog_nopeers') | 0.50 | 0.50 | 0.33 | 0.33 | 0.33 |
| ('GP', 'insight_global') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 27.00 | 0.51 | 0.43 | 0.14 | 0.64 | 0.25 | 0.48 | 0.88 |
| crowd | 43.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.37 | 0.00 | 0.83 |
| goal_recog | 43.00 | 0.71 | 0.27 | 0.15 | 0.27 | 0.58 | 0.26 | 0.92 |
| goal_recog_nopeers | 43.00 | 0.62 | 0.36 | 0.23 | 0.46 | 0.42 | 0.40 | 1.00 |
| insight_global | 43.00 | 0.86 | 0.00 | 0.10 | 0.09 | 0.18 | 0.30 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.27 | 0.63 |
| crowd | 0.00 | 0.03 | 0.97 |
| goal_recog | 0.08 | 0.24 | 0.68 |
| goal_recog_nopeers | 0.11 | 0.46 | 0.43 |
| insight_global | 0.11 | 0.89 | 0.00 |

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
    GP   NaN       313    0.019      0.444

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

