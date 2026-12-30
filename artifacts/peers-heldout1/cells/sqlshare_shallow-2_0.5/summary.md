# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog 0.08 vs best reference crowd 0.00 (gap +0.08, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| crowd | 0.00 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.50 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| crowd | 0.00 |
| goal_recog | 0.75 |
| goal_recog_nopeers | 0.75 |
| insight_global | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| crowd | 0.12 |
| goal_recog | 0.55 |
| goal_recog_nopeers | 0.55 |
| insight_global | 0.17 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.00 | 0.00 | 0.75 |
| ('GP', 'goal_recog_nopeers') | 0.00 | 0.00 | 0.00 | 0.00 | 0.75 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 31.00 | 0.71 | 0.38 | 0.51 | 0.19 | 0.52 | 0.10 | 0.94 |
| crowd | 61.00 | 1.00 | 0.00 | 0.44 | 0.00 | 0.44 | 0.00 | 0.56 |
| goal_recog | 61.00 | 0.75 | 0.27 | 0.40 | 0.17 | 0.55 | 0.08 | 0.99 |
| goal_recog_nopeers | 61.00 | 0.75 | 0.27 | 0.30 | 0.17 | 0.47 | 0.08 | 1.00 |
| insight_global | 61.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.38 | 0.00 | 0.66 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.02 | 0.43 | 0.55 |
| crowd | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.02 | 0.16 | 0.82 |
| goal_recog_nopeers | 0.02 | 0.38 | 0.60 |
| insight_global | 0.00 | 0.85 | 0.15 |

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
    GP   NaN       302    0.013      0.314

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

