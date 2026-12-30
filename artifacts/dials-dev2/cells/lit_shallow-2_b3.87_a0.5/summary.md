# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=78 sessions; best trajectory goal_recog 0.32 vs best reference insight_global 0.08 (gap +0.25, p=9.59e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.05 |
| goal_recog | 0.44 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.10 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.08 |
| goal_recog | 0.61 |
| insight_generic | 0.03 |
| insight_global | 0.07 |
| predicate_relax | 0.15 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.43 |
| goal_recog | 0.58 |
| insight_generic | 0.24 |
| insight_global | 0.26 |
| predicate_relax | 0.48 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.24 | 0.31 | 0.32 | 0.48 | 0.57 |
| ('GP', 'current') | 0.02 | 0.04 | 0.03 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.26 | 0.32 | 0.38 | 0.52 | 0.60 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.02 | 0.04 | 0.07 | 0.10 | 0.16 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 261.00 | 0.38 | 0.69 | 0.09 | 0.63 | 0.36 | 0.41 | 0.99 |
| current | 279.00 | 0.92 | 0.04 | 1.00 | 0.07 | 1.00 | 0.10 | 1.00 |
| goal_recog | 516.00 | 0.62 | 0.33 | 0.31 | 0.30 | 0.66 | 0.28 | 1.00 |
| insight_generic | 516.00 | 0.95 | 0.05 | 0.30 | 0.03 | 0.52 | 0.05 | 1.00 |
| insight_global | 516.00 | 0.93 | 0.05 | 0.30 | 0.08 | 0.52 | 0.09 | 1.00 |
| predicate_relax | 279.00 | 0.78 | 0.19 | 0.21 | 0.22 | 0.44 | 0.20 | 1.00 |
| random | 516.00 | 0.99 | 0.00 | 0.80 | 0.01 | 0.80 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.45 | 0.34 |
| current | 0.10 | 0.28 | 0.62 |
| goal_recog | 0.16 | 0.50 | 0.34 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.02 | 0.75 | 0.23 |
| predicate_relax | 0.08 | 0.26 | 0.67 |
| random | 0.00 | 0.12 | 0.87 |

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
    GP   NaN       161    0.547      0.662

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

