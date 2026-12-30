# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=28 sessions; best trajectory goal_recog 0.13 vs best reference insight_generic 0.04 (gap +0.10, p=0.043); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| current | 0.00 |
| goal_recog | 0.21 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.07 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.00 |
| goal_recog | 0.30 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.30 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.32 |
| goal_recog | 0.42 |
| insight_generic | 0.22 |
| insight_global | 0.26 |
| predicate_relax | 0.35 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.03 | 0.10 | 0.10 | 0.20 | 0.27 |
| ('GP', 'current') | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.10 | 0.13 | 0.10 | 0.20 | 0.30 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.00 | 0.07 | 0.07 | 0.13 | 0.27 |
| ('GP', 'random') | 0.00 | 0.03 | 0.00 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 59.00 | 0.70 | 0.33 | 0.23 | 0.37 | 0.38 | 0.20 | 0.95 |
| current | 59.00 | 0.96 | 0.07 | 1.00 | 0.03 | 1.00 | 0.02 | 1.00 |
| goal_recog | 173.00 | 0.88 | 0.12 | 0.51 | 0.14 | 0.67 | 0.13 | 1.00 |
| insight_generic | 173.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.38 | 0.03 | 1.00 |
| insight_global | 173.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.38 | 0.03 | 1.00 |
| predicate_relax | 59.00 | 0.84 | 0.07 | 0.25 | 0.13 | 0.51 | 0.12 | 1.00 |
| random | 173.00 | 0.99 | 0.02 | 0.88 | 0.01 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.34 | 0.54 |
| current | 0.02 | 0.03 | 0.95 |
| goal_recog | 0.07 | 0.35 | 0.58 |
| insight_generic | 0.01 | 0.60 | 0.40 |
| insight_global | 0.01 | 0.83 | 0.16 |
| predicate_relax | 0.10 | 0.06 | 0.84 |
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
    GP   NaN       161    0.186      0.362

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

