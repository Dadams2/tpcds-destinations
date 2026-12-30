# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=50 sessions; best trajectory attention_belief 0.30 vs best reference insight_global 0.10 (gap +0.20, p=0.000591); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.08 |
| goal_recog | 0.16 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.12 |
| goal_recog | 0.34 |
| insight_generic | 0.07 |
| insight_global | 0.08 |
| predicate_relax | 0.25 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.27 |
| goal_recog | 0.35 |
| insight_generic | 0.30 |
| insight_global | 0.30 |
| predicate_relax | 0.33 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.42 | 0.49 | 0.49 | 0.42 | 0.54 |
| ('GP', 'current') | 0.14 | 0.20 | 0.12 | 0.10 | 0.12 |
| ('GP', 'goal_recog') | 0.39 | 0.34 | 0.41 | 0.32 | 0.34 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.24 | 0.32 | 0.15 | 0.15 | 0.25 |
| ('GP', 'random') | 0.02 | 0.09 | 0.05 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 303.00 | 0.50 | 0.58 | 0.15 | 0.49 | 0.32 | 0.33 | 1.00 |
| current | 304.00 | 0.91 | 0.10 | 1.00 | 0.09 | 1.00 | 0.09 | 1.00 |
| goal_recog | 382.00 | 0.84 | 0.17 | 0.44 | 0.16 | 0.70 | 0.21 | 1.00 |
| insight_generic | 382.00 | 0.93 | 0.07 | 0.30 | 0.04 | 0.30 | 0.09 | 1.00 |
| insight_global | 382.00 | 0.89 | 0.07 | 0.30 | 0.11 | 0.30 | 0.12 | 1.00 |
| predicate_relax | 304.00 | 0.69 | 0.34 | 0.16 | 0.28 | 0.47 | 0.19 | 1.00 |
| random | 382.00 | 0.95 | 0.06 | 0.79 | 0.03 | 0.79 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.42 | 0.43 |
| current | 0.09 | 0.04 | 0.88 |
| goal_recog | 0.10 | 0.39 | 0.51 |
| insight_generic | 0.02 | 0.47 | 0.51 |
| insight_global | 0.03 | 0.75 | 0.23 |
| predicate_relax | 0.12 | 0.16 | 0.72 |
| random | 0.01 | 0.06 | 0.94 |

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
    GP   NaN       161    0.503      0.446

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

