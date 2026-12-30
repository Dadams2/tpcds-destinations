# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.45 vs best reference crowd 0.00 (gap +0.45, p=0.0156); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| crowd | 0.00 |
| goal_recog | 0.45 |
| goal_recog_nopeers | 0.45 |
| insight_global | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| crowd | 0.00 |
| goal_recog | 0.47 |
| goal_recog_nopeers | 0.47 |
| insight_global | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| crowd | 0.16 |
| goal_recog | 0.65 |
| goal_recog_nopeers | 0.58 |
| insight_global | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.35 | 0.29 | 0.41 | 0.29 | 0.47 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.35 | 0.41 | 0.41 | 0.41 | 0.47 |
| ('GP', 'goal_recog_nopeers') | 0.35 | 0.41 | 0.41 | 0.41 | 0.47 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 50.00 | 0.41 | 0.58 | 0.22 | 0.80 | 0.26 | 0.50 | 0.97 |
| crowd | 86.00 | 1.00 | 0.00 | 0.62 | 0.00 | 0.86 | 0.00 | 0.86 |
| goal_recog | 86.00 | 0.48 | 0.64 | 0.16 | 0.35 | 0.38 | 0.45 | 0.99 |
| goal_recog_nopeers | 86.00 | 0.46 | 0.64 | 0.10 | 0.40 | 0.30 | 0.45 | 1.00 |
| insight_global | 86.00 | 1.00 | 0.00 | 0.63 | 0.00 | 0.63 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.20 | 0.58 |
| crowd | 0.00 | 0.11 | 0.89 |
| goal_recog | 0.23 | 0.27 | 0.50 |
| goal_recog_nopeers | 0.23 | 0.41 | 0.36 |
| insight_global | 0.00 | 0.86 | 0.14 |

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
    GP   NaN       449    0.038       0.47

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

