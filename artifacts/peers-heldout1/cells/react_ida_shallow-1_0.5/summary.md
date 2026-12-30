# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=38 sessions; best trajectory attention_belief 0.89 vs best reference insight_global 0.08 (gap +0.81, p=6.01e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.79 |
| crowd | 0.03 |
| goal_recog | 0.39 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.08 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| crowd | 0.02 |
| goal_recog | 0.44 |
| goal_recog_nopeers | 0.53 |
| insight_global | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| crowd | 0.22 |
| goal_recog | 0.47 |
| goal_recog_nopeers | 0.52 |
| insight_global | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.95 | 0.95 | 0.91 | 0.88 | 1.00 |
| ('GP', 'crowd') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'goal_recog') | 0.40 | 0.42 | 0.47 | 0.47 | 0.44 |
| ('GP', 'goal_recog_nopeers') | 0.63 | 0.63 | 0.58 | 0.56 | 0.54 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 147.00 | 0.07 | 0.92 | 0.29 | 0.89 | 0.55 | 0.90 | 1.00 |
| crowd | 148.00 | 1.00 | 0.00 | 0.23 | 0.00 | 0.45 | 0.01 | 0.99 |
| goal_recog | 148.00 | 0.40 | 0.65 | 0.52 | 0.53 | 0.72 | 0.49 | 1.00 |
| goal_recog_nopeers | 148.00 | 0.35 | 0.70 | 0.58 | 0.68 | 0.70 | 0.61 | 0.97 |
| insight_global | 148.00 | 0.94 | 0.14 | 0.38 | 0.07 | 0.80 | 0.07 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.36 | 0.31 | 0.33 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.15 | 0.28 | 0.57 |
| goal_recog_nopeers | 0.22 | 0.36 | 0.42 |
| insight_global | 0.01 | 0.73 | 0.25 |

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
    GP   NaN       302    0.209      0.456

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

