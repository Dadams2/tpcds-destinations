# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=24 sessions; best trajectory goal_recog_nopeers 0.35 vs best reference insight_global 0.12 (gap +0.23, p=0.0362); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| crowd | 0.08 |
| goal_recog | 0.62 |
| goal_recog_nopeers | 0.58 |
| insight_global | 0.12 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| crowd | 0.08 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.75 |
| insight_global | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| crowd | 0.20 |
| goal_recog | 0.70 |
| goal_recog_nopeers | 0.74 |
| insight_global | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.12 | 0.12 | 0.17 | 0.29 |
| ('GP', 'crowd') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.12 | 0.38 | 0.38 | 0.46 | 0.58 |
| ('GP', 'goal_recog_nopeers') | 0.12 | 0.38 | 0.38 | 0.46 | 0.54 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 390.00 | 0.59 | 0.47 | 0.14 | 0.43 | 0.37 | 0.22 | 0.99 |
| crowd | 978.00 | 0.86 | 0.28 | 0.25 | 0.14 | 0.42 | 0.07 | 0.84 |
| goal_recog | 978.00 | 0.47 | 0.69 | 0.16 | 0.49 | 0.46 | 0.33 | 1.00 |
| goal_recog_nopeers | 978.00 | 0.53 | 0.57 | 0.08 | 0.44 | 0.28 | 0.33 | 1.00 |
| insight_global | 978.00 | 0.86 | 0.03 | 0.36 | 0.16 | 0.70 | 0.20 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.42 | 0.46 |
| crowd | 0.01 | 0.07 | 0.91 |
| goal_recog | 0.14 | 0.24 | 0.61 |
| goal_recog_nopeers | 0.15 | 0.37 | 0.48 |
| insight_global | 0.04 | 0.67 | 0.29 |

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
    GP   NaN       313    0.077      0.322

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

