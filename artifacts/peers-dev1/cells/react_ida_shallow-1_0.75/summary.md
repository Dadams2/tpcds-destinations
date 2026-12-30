# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=37 sessions; best trajectory attention_belief 0.85 vs best reference insight_global 0.14 (gap +0.72, p=9.22e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.76 |
| crowd | 0.00 |
| goal_recog | 0.38 |
| goal_recog_nopeers | 0.51 |
| insight_global | 0.14 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.00 |
| goal_recog | 0.34 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.11 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| crowd | 0.19 |
| goal_recog | 0.49 |
| goal_recog_nopeers | 0.54 |
| insight_global | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.89 | 0.89 | 0.95 | 0.89 | 1.00 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.23 | 0.29 | 0.32 | 0.36 | 0.34 |
| ('GP', 'goal_recog_nopeers') | 0.52 | 0.57 | 0.59 | 0.52 | 0.50 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 133.00 | 0.10 | 0.85 | 0.13 | 0.88 | 0.32 | 0.90 | 0.98 |
| crowd | 134.00 | 1.00 | 0.00 | 0.42 | 0.00 | 0.98 | 0.00 | 0.98 |
| goal_recog | 134.00 | 0.62 | 0.21 | 0.48 | 0.39 | 0.68 | 0.37 | 0.98 |
| goal_recog_nopeers | 134.00 | 0.63 | 0.29 | 0.47 | 0.43 | 0.66 | 0.53 | 1.00 |
| insight_global | 134.00 | 0.93 | 0.03 | 0.16 | 0.07 | 0.36 | 0.10 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.44 | 0.29 | 0.27 |
| crowd | 0.00 | 0.02 | 0.98 |
| goal_recog | 0.14 | 0.39 | 0.48 |
| goal_recog_nopeers | 0.28 | 0.41 | 0.31 |
| insight_global | 0.03 | 0.79 | 0.18 |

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
    GP   NaN       465    0.155        0.4

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

