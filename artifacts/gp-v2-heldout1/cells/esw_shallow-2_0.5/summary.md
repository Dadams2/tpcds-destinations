# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=20 sessions; best trajectory goal_recog 0.14 vs best reference insight_global 0.05 (gap +0.09, p=0.0371); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.05 |
| goal_recog | 0.20 |
| insight_generic | 0.00 |
| insight_global | 0.05 |
| predicate_relax | 0.15 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.10 |
| goal_recog | 0.38 |
| insight_generic | 0.00 |
| insight_global | 0.05 |
| predicate_relax | 0.29 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.53 |
| goal_recog | 0.53 |
| insight_generic | 0.24 |
| insight_global | 0.29 |
| predicate_relax | 0.54 |
| random | 0.39 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.10 | 0.05 | 0.00 | 0.10 | 0.38 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.05 |
| ('GP', 'goal_recog') | 0.14 | 0.14 | 0.19 | 0.19 | 0.14 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.00 | 0.05 | 0.05 | 0.05 | 0.10 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 220.00 | 0.75 | 0.27 | 0.19 | 0.23 | 0.33 | 0.14 | 1.00 |
| current | 237.00 | 0.99 | 0.00 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 580.00 | 0.89 | 0.15 | 0.18 | 0.14 | 0.33 | 0.13 | 1.00 |
| insight_generic | 580.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.72 | 0.00 | 1.00 |
| insight_global | 580.00 | 0.98 | 0.00 | 0.37 | 0.05 | 0.72 | 0.03 | 1.00 |
| predicate_relax | 237.00 | 0.95 | 0.03 | 0.22 | 0.05 | 0.46 | 0.06 | 1.00 |
| random | 580.00 | 0.99 | 0.00 | 0.92 | 0.01 | 0.92 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.43 | 0.50 |
| current | 0.01 | 0.04 | 0.95 |
| goal_recog | 0.07 | 0.31 | 0.62 |
| insight_generic | 0.00 | 0.31 | 0.69 |
| insight_global | 0.01 | 0.92 | 0.08 |
| predicate_relax | 0.03 | 0.07 | 0.91 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       300     0.07      0.311

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

