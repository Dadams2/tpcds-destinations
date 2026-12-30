# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=83 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.08 (gap +0.21, p=2.01e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.10 |
| current | 0.02 |
| goal_recog | 0.22 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.04 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.03 |
| goal_recog | 0.21 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.06 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.33 |
| goal_recog | 0.46 |
| insight_generic | 0.19 |
| insight_global | 0.29 |
| predicate_relax | 0.34 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.23 | 0.17 | 0.17 | 0.14 | 0.21 |
| ('GP', 'current') | 0.04 | 0.02 | 0.05 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.49 | 0.34 | 0.27 | 0.23 | 0.24 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.06 | 0.07 | 0.06 | 0.06 | 0.07 |
| ('GP', 'random') | 0.00 | 0.00 | 0.01 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 844.00 | 0.74 | 0.31 | 0.19 | 0.29 | 0.40 | 0.18 | 0.99 |
| current | 863.00 | 0.94 | 0.08 | 1.00 | 0.06 | 1.00 | 0.03 | 1.00 |
| goal_recog | 2092.00 | 0.89 | 0.06 | 0.15 | 0.11 | 0.41 | 0.20 | 1.00 |
| insight_generic | 2092.00 | 0.95 | 0.05 | 0.18 | 0.06 | 0.36 | 0.05 | 1.00 |
| insight_global | 2092.00 | 0.85 | 0.17 | 0.18 | 0.20 | 0.36 | 0.12 | 1.00 |
| predicate_relax | 863.00 | 0.95 | 0.05 | 0.23 | 0.05 | 0.52 | 0.06 | 1.00 |
| random | 2092.00 | 0.99 | 0.00 | 0.91 | 0.01 | 0.91 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.52 | 0.41 |
| current | 0.03 | 0.02 | 0.95 |
| goal_recog | 0.07 | 0.42 | 0.51 |
| insight_generic | 0.01 | 0.41 | 0.58 |
| insight_global | 0.03 | 0.90 | 0.07 |
| predicate_relax | 0.02 | 0.18 | 0.79 |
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
    GP   NaN       290    0.366      0.241

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

