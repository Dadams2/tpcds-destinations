# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=49 sessions; best trajectory goal_recog 0.31 vs best reference insight_generic 0.04 (gap +0.27, p=0.000297); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.02 |
| goal_recog | 0.37 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.08 |
| goal_recog | 0.56 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.28 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.36 |
| goal_recog | 0.54 |
| insight_generic | 0.24 |
| insight_global | 0.26 |
| predicate_relax | 0.39 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.27 | 0.27 | 0.36 | 0.36 | 0.50 |
| ('GP', 'current') | 0.03 | 0.02 | 0.05 | 0.05 | 0.08 |
| ('GP', 'goal_recog') | 0.30 | 0.30 | 0.45 | 0.48 | 0.56 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.03 | 0.08 | 0.16 | 0.20 | 0.28 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 94.00 | 0.25 | 0.96 | 0.13 | 0.74 | 0.39 | 0.45 | 0.98 |
| current | 94.00 | 0.90 | 0.12 | 1.00 | 0.09 | 1.00 | 0.09 | 1.00 |
| goal_recog | 172.00 | 0.51 | 0.51 | 0.56 | 0.49 | 0.71 | 0.37 | 1.00 |
| insight_generic | 172.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.34 | 0.04 | 1.00 |
| insight_global | 172.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.34 | 0.04 | 1.00 |
| predicate_relax | 94.00 | 0.43 | 0.75 | 0.29 | 0.57 | 1.00 | 0.32 | 1.00 |
| random | 172.00 | 0.98 | 0.02 | 0.87 | 0.02 | 0.87 | 0.02 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.29 | 0.48 |
| current | 0.09 | 0.02 | 0.89 |
| goal_recog | 0.20 | 0.32 | 0.48 |
| insight_generic | 0.01 | 0.48 | 0.52 |
| insight_global | 0.01 | 0.88 | 0.12 |
| predicate_relax | 0.21 | 0.05 | 0.74 |
| random | 0.00 | 0.02 | 0.97 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| attention_belief | 0.25 | 0.00 |  |  |  |
| attention_belief | 0.50 | 0.00 |  |  |  |
| attention_belief | 1.00 | 0.00 |  |  |  |
| current | 0.25 | 0.00 |  |  |  |
| current | 0.50 | 0.00 |  |  |  |
| current | 1.00 | 0.00 |  |  |  |
| goal_recog | 0.25 | 0.00 |  |  |  |
| goal_recog | 0.50 | 0.00 |  |  |  |
| goal_recog | 1.00 | 0.00 |  |  |  |
| insight_generic | 0.25 | 0.00 |  |  |  |
| insight_generic | 0.50 | 0.00 |  |  |  |
| insight_generic | 1.00 | 0.00 |  |  |  |
| insight_global | 0.25 | 0.00 |  |  |  |
| insight_global | 0.50 | 0.00 |  |  |  |
| insight_global | 1.00 | 0.00 |  |  |  |
| predicate_relax | 0.25 | 0.00 |  |  |  |
| predicate_relax | 0.50 | 0.00 |  |  |  |
| predicate_relax | 1.00 | 0.00 |  |  |  |
| random | 0.25 | 0.00 |  |  |  |
| random | 0.50 | 0.00 |  |  |  |
| random | 1.00 | 0.00 |  |  |  |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    GP   NaN       161    0.398      0.709

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

