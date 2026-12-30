# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=50 sessions; best trajectory goal_recog 0.26 vs best reference insight_global 0.08 (gap +0.18, p=0.000681); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| current | 0.00 |
| goal_recog | 0.26 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.02 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.02 |
| goal_recog | 0.33 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.16 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.30 |
| goal_recog | 0.43 |
| insight_generic | 0.26 |
| insight_global | 0.28 |
| predicate_relax | 0.30 |
| random | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.23 | 0.16 | 0.20 | 0.21 | 0.33 |
| ('GP', 'current') | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 |
| ('GP', 'goal_recog') | 0.31 | 0.29 | 0.33 | 0.36 | 0.34 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.03 | 0.05 | 0.07 | 0.10 | 0.16 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 195.00 | 0.71 | 0.37 | 0.17 | 0.32 | 0.38 | 0.23 | 0.99 |
| current | 211.00 | 0.99 | 0.00 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 428.00 | 0.85 | 0.11 | 0.19 | 0.17 | 0.52 | 0.22 | 1.00 |
| insight_generic | 428.00 | 0.96 | 0.00 | 0.30 | 0.08 | 0.60 | 0.05 | 1.00 |
| insight_global | 428.00 | 0.95 | 0.00 | 0.30 | 0.08 | 0.60 | 0.09 | 1.00 |
| predicate_relax | 211.00 | 0.92 | 0.07 | 0.26 | 0.06 | 0.86 | 0.04 | 1.00 |
| random | 428.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.41 | 0.49 |
| current | 0.01 | 0.01 | 0.98 |
| goal_recog | 0.09 | 0.49 | 0.42 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.03 | 0.78 | 0.19 |
| predicate_relax | 0.03 | 0.17 | 0.80 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       161    0.379      0.417

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

