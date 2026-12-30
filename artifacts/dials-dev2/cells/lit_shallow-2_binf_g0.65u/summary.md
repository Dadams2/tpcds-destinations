# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=25 sessions; best trajectory goal_recog 0.28 vs best reference insight_global 0.20 (gap +0.08, p=0.446); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.12 |
| current | 0.04 |
| goal_recog | 0.24 |
| insight_generic | 0.12 |
| insight_global | 0.20 |
| predicate_relax | 0.04 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| current | 0.07 |
| goal_recog | 0.25 |
| insight_generic | 0.11 |
| insight_global | 0.18 |
| predicate_relax | 0.11 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.31 |
| goal_recog | 0.43 |
| insight_generic | 0.28 |
| insight_global | 0.38 |
| predicate_relax | 0.31 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.32 | 0.32 | 0.14 | 0.18 | 0.14 |
| ('GP', 'current') | 0.07 | 0.11 | 0.07 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.43 | 0.36 | 0.25 | 0.25 | 0.25 |
| ('GP', 'insight_generic') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'insight_global') | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 |
| ('GP', 'predicate_relax') | 0.07 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 95.00 | 0.72 | 0.21 | 0.11 | 0.25 | 0.37 | 0.18 | 0.89 |
| current | 98.00 | 0.98 | 0.04 | 1.00 | 0.04 | 1.00 | 0.02 | 1.00 |
| goal_recog | 205.00 | 0.91 | 0.10 | 0.20 | 0.11 | 0.46 | 0.16 | 0.98 |
| insight_generic | 205.00 | 0.86 | 0.14 | 0.30 | 0.18 | 0.38 | 0.12 | 1.00 |
| insight_global | 205.00 | 0.84 | 0.14 | 0.30 | 0.18 | 0.38 | 0.18 | 1.00 |
| predicate_relax | 98.00 | 0.99 | 0.00 | 0.28 | 0.00 | 0.60 | 0.02 | 1.00 |
| random | 205.00 | 1.00 | 0.00 | 0.85 | 0.01 | 0.85 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.50 | 0.43 |
| current | 0.02 | 0.07 | 0.91 |
| goal_recog | 0.07 | 0.40 | 0.54 |
| insight_generic | 0.02 | 0.47 | 0.51 |
| insight_global | 0.04 | 0.81 | 0.15 |
| predicate_relax | 0.01 | 0.13 | 0.86 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       161    0.174      0.252

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

