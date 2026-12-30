# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.45 vs best reference insight_global 0.09 (gap +0.36, p=0.141); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| crowd | 0.00 |
| goal_recog | 0.36 |
| goal_recog_nopeers | 0.36 |
| insight_global | 0.09 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| crowd | 0.00 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| crowd | 0.38 |
| goal_recog | 0.55 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.42 | 0.33 | 0.42 | 0.67 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'goal_recog_nopeers') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 65.00 | 0.63 | 0.25 | 0.27 | 0.56 | 0.30 | 0.35 | 0.82 |
| crowd | 95.00 | 1.00 | 0.00 | 0.10 | 0.00 | 0.27 | 0.00 | 0.96 |
| goal_recog | 95.00 | 0.72 | 0.29 | 0.12 | 0.27 | 0.42 | 0.32 | 0.97 |
| goal_recog_nopeers | 95.00 | 0.70 | 0.29 | 0.09 | 0.27 | 0.30 | 0.32 | 1.00 |
| insight_global | 95.00 | 0.99 | 0.00 | 0.21 | 0.00 | 0.48 | 0.05 | 0.89 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.15 | 0.73 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.13 | 0.21 | 0.66 |
| goal_recog_nopeers | 0.13 | 0.32 | 0.55 |
| insight_global | 0.03 | 0.80 | 0.17 |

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
    GP   NaN       465    0.026      0.451

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

