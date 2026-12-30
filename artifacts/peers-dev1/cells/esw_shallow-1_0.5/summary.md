# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=42 sessions; best trajectory goal_recog_nopeers 0.54 vs best reference insight_global 0.05 (gap +0.49, p=1.51e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| crowd | 0.00 |
| goal_recog | 0.50 |
| goal_recog_nopeers | 0.52 |
| insight_global | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| crowd | 0.00 |
| goal_recog | 0.55 |
| goal_recog_nopeers | 0.57 |
| insight_global | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| crowd | 0.18 |
| goal_recog | 0.57 |
| goal_recog_nopeers | 0.57 |
| insight_global | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.41 | 0.27 | 0.43 | 0.57 |
| ('GP', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.66 | 0.43 | 0.41 | 0.50 | 0.50 |
| ('GP', 'goal_recog_nopeers') | 0.75 | 0.52 | 0.48 | 0.50 | 0.50 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 325.00 | 0.40 | 0.53 | 0.30 | 0.70 | 0.40 | 0.43 | 0.99 |
| crowd | 688.00 | 1.00 | 0.00 | 0.32 | 0.00 | 0.43 | 0.00 | 0.95 |
| goal_recog | 688.00 | 0.48 | 0.60 | 0.28 | 0.48 | 0.62 | 0.40 | 1.00 |
| goal_recog_nopeers | 688.00 | 0.43 | 0.64 | 0.22 | 0.54 | 0.62 | 0.46 | 1.00 |
| insight_global | 688.00 | 0.99 | 0.00 | 0.28 | 0.01 | 0.70 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.35 | 0.47 |
| crowd | 0.00 | 0.10 | 0.90 |
| goal_recog | 0.18 | 0.27 | 0.56 |
| goal_recog_nopeers | 0.22 | 0.34 | 0.45 |
| insight_global | 0.00 | 0.78 | 0.22 |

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
    GP   NaN       313    0.163      0.336

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

