# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=49 sessions; best trajectory goal_recog 0.38 vs best reference insight_global 0.06 (gap +0.32, p=0.000158); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.04 |
| goal_recog | 0.43 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.06 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.14 |
| goal_recog | 0.49 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.39 |
| goal_recog | 0.49 |
| insight_generic | 0.22 |
| insight_global | 0.28 |
| predicate_relax | 0.40 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.39 | 0.29 | 0.35 | 0.37 | 0.65 |
| ('GP', 'current') | 0.08 | 0.04 | 0.06 | 0.04 | 0.12 |
| ('GP', 'goal_recog') | 0.41 | 0.35 | 0.35 | 0.43 | 0.49 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.10 | 0.06 | 0.06 | 0.02 | 0.08 |
| ('GP', 'random') | 0.04 | 0.04 | 0.00 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 352.00 | 0.54 | 0.42 | 0.26 | 0.52 | 0.39 | 0.34 | 0.98 |
| current | 353.00 | 0.91 | 0.09 | 1.00 | 0.07 | 1.00 | 0.04 | 1.00 |
| goal_recog | 797.00 | 0.44 | 0.73 | 0.37 | 0.49 | 0.73 | 0.38 | 1.00 |
| insight_generic | 797.00 | 1.00 | 0.01 | 0.38 | 0.01 | 0.50 | 0.00 | 1.00 |
| insight_global | 797.00 | 0.98 | 0.01 | 0.38 | 0.01 | 0.50 | 0.03 | 1.00 |
| predicate_relax | 353.00 | 0.91 | 0.11 | 0.28 | 0.09 | 0.59 | 0.07 | 1.00 |
| random | 797.00 | 0.98 | 0.01 | 0.92 | 0.01 | 0.92 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.35 | 0.49 |
| current | 0.04 | 0.01 | 0.95 |
| goal_recog | 0.14 | 0.29 | 0.57 |
| insight_generic | 0.00 | 0.22 | 0.78 |
| insight_global | 0.01 | 0.81 | 0.18 |
| predicate_relax | 0.03 | 0.07 | 0.90 |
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
    GP   NaN       450     0.14      0.308

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

