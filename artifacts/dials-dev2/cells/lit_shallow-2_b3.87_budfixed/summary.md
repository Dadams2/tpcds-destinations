# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=73 sessions; best trajectory goal_recog 0.32 vs best reference insight_global 0.08 (gap +0.23, p=6.92e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.01 |
| goal_recog | 0.37 |
| insight_generic | 0.03 |
| insight_global | 0.08 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.08 |
| goal_recog | 0.61 |
| insight_generic | 0.02 |
| insight_global | 0.07 |
| predicate_relax | 0.16 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.42 |
| goal_recog | 0.59 |
| insight_generic | 0.22 |
| insight_global | 0.26 |
| predicate_relax | 0.44 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.30 | 0.32 | 0.31 | 0.42 | 0.63 |
| ('GP', 'current') | 0.07 | 0.05 | 0.03 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.30 | 0.33 | 0.40 | 0.51 | 0.61 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.08 | 0.06 | 0.09 | 0.14 | 0.18 |
| ('GP', 'random') | 0.01 | 0.00 | 0.01 | 0.02 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 260.00 | 0.38 | 0.72 | 0.15 | 0.57 | 0.33 | 0.45 | 0.99 |
| current | 260.00 | 0.97 | 0.01 | 1.00 | 0.05 | 1.00 | 0.05 | 1.00 |
| goal_recog | 485.00 | 0.53 | 0.55 | 0.38 | 0.42 | 0.70 | 0.34 | 1.00 |
| insight_generic | 485.00 | 0.98 | 0.00 | 0.18 | 0.00 | 0.50 | 0.05 | 1.00 |
| insight_global | 485.00 | 0.95 | 0.00 | 0.18 | 0.07 | 0.50 | 0.10 | 1.00 |
| predicate_relax | 260.00 | 0.80 | 0.20 | 0.32 | 0.18 | 0.58 | 0.16 | 1.00 |
| random | 485.00 | 1.00 | 0.00 | 0.87 | 0.00 | 0.87 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.33 | 0.49 |
| current | 0.05 | 0.02 | 0.92 |
| goal_recog | 0.15 | 0.38 | 0.47 |
| insight_generic | 0.01 | 0.47 | 0.53 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.07 | 0.08 | 0.84 |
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
    GP   NaN       161     0.54      0.672

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

