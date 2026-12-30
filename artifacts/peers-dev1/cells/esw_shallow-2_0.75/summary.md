# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=37 sessions; best trajectory goal_recog_nopeers 0.31 vs best reference insight_global 0.08 (gap +0.23, p=0.000818); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| crowd | 0.00 |
| goal_recog | 0.51 |
| goal_recog_nopeers | 0.51 |
| insight_global | 0.08 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| crowd | 0.00 |
| goal_recog | 0.62 |
| goal_recog_nopeers | 0.65 |
| insight_global | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| crowd | 0.29 |
| goal_recog | 0.77 |
| goal_recog_nopeers | 0.71 |
| insight_global | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.05 | 0.05 | 0.11 | 0.30 | 0.38 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.11 | 0.16 | 0.32 | 0.41 | 0.59 |
| ('GP', 'goal_recog_nopeers') | 0.14 | 0.22 | 0.32 | 0.38 | 0.62 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 429.00 | 0.69 | 0.31 | 0.16 | 0.37 | 0.38 | 0.21 | 0.99 |
| crowd | 1078.00 | 1.00 | 0.00 | 0.14 | 0.00 | 0.42 | 0.00 | 0.94 |
| goal_recog | 1078.00 | 0.71 | 0.33 | 0.20 | 0.26 | 0.45 | 0.23 | 1.00 |
| goal_recog_nopeers | 1078.00 | 0.69 | 0.37 | 0.17 | 0.26 | 0.52 | 0.27 | 1.00 |
| insight_global | 1078.00 | 0.96 | 0.00 | 0.29 | 0.03 | 0.59 | 0.13 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.37 | 0.55 |
| crowd | 0.00 | 0.08 | 0.92 |
| goal_recog | 0.10 | 0.23 | 0.66 |
| goal_recog_nopeers | 0.13 | 0.34 | 0.53 |
| insight_global | 0.05 | 0.71 | 0.25 |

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
    GP   NaN       465     0.08      0.299

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

