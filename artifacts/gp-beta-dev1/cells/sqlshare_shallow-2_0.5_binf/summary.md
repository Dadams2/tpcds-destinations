# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory goal_recog 0.16 vs best reference insight_global 0.14 (gap +0.02, p=0.875); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.14 |
| goal_recog | 0.43 |
| insight_generic | 0.00 |
| insight_global | 0.14 |
| predicate_relax | 0.14 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.14 |
| goal_recog | 0.57 |
| insight_generic | 0.00 |
| insight_global | 0.14 |
| predicate_relax | 0.29 |
| random | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| current | 0.77 |
| goal_recog | 0.93 |
| insight_generic | 0.29 |
| insight_global | 0.26 |
| predicate_relax | 0.84 |
| random | 0.56 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.14 | 0.00 | 0.00 | 0.29 | 0.71 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 |
| ('GP', 'goal_recog') | 0.14 | 0.00 | 0.14 | 0.29 | 0.57 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.29 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 41.00 | 0.28 | 0.80 | 0.12 | 0.80 | 0.29 | 0.41 | 0.81 |
| current | 41.00 | 0.92 | 0.10 | 1.00 | 0.05 | 1.00 | 0.02 | 1.00 |
| goal_recog | 71.00 | 0.32 | 1.00 | 0.01 | 0.67 | 0.26 | 0.35 | 0.95 |
| insight_generic | 71.00 | 1.00 | 0.00 | 0.28 | 0.00 | 1.00 | 0.00 | 1.00 |
| insight_global | 71.00 | 0.65 | 0.44 | 0.28 | 0.22 | 1.00 | 0.11 | 1.00 |
| predicate_relax | 41.00 | 0.95 | 0.10 | 0.15 | 0.05 | 1.00 | 0.02 | 1.00 |
| random | 71.00 | 0.98 | 0.00 | 0.95 | 0.03 | 0.95 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.34 | 0.55 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.11 | 0.39 | 0.50 |
| insight_generic | 0.00 | 0.30 | 0.70 |
| insight_global | 0.02 | 0.92 | 0.06 |
| predicate_relax | 0.02 | 0.01 | 0.97 |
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
    GP   NaN       161    0.043      0.617

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

