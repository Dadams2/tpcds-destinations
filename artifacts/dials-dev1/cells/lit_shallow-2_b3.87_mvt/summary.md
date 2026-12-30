# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=52 sessions; best trajectory goal_recog 0.21 vs best reference insight_global 0.06 (gap +0.15, p=0.00688); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.19 |
| current | 0.02 |
| goal_recog | 0.27 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.02 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| current | 0.07 |
| goal_recog | 0.61 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.12 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.37 |
| goal_recog | 0.53 |
| insight_generic | 0.23 |
| insight_global | 0.25 |
| predicate_relax | 0.38 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.07 | 0.14 | 0.25 | 0.37 | 0.56 |
| ('GP', 'current') | 0.02 | 0.02 | 0.04 | 0.05 | 0.07 |
| ('GP', 'goal_recog') | 0.09 | 0.16 | 0.32 | 0.40 | 0.56 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.02 | 0.02 | 0.04 | 0.09 | 0.14 |
| ('GP', 'random') | 0.00 | 0.04 | 0.04 | 0.02 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 137.00 | 0.36 | 0.65 | 0.26 | 0.71 | 0.35 | 0.42 | 0.95 |
| current | 138.00 | 0.98 | 0.00 | 1.00 | 0.00 | 1.00 | 0.04 | 1.00 |
| goal_recog | 369.00 | 0.65 | 0.38 | 0.28 | 0.36 | 0.73 | 0.22 | 0.99 |
| insight_generic | 369.00 | 0.98 | 0.00 | 0.28 | 0.00 | 0.52 | 0.04 | 1.00 |
| insight_global | 369.00 | 0.97 | 0.00 | 0.28 | 0.02 | 0.52 | 0.09 | 1.00 |
| predicate_relax | 138.00 | 0.91 | 0.12 | 0.21 | 0.07 | 0.45 | 0.07 | 1.00 |
| random | 369.00 | 0.98 | 0.02 | 0.90 | 0.02 | 0.90 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.44 | 0.42 |
| current | 0.04 | 0.09 | 0.87 |
| goal_recog | 0.10 | 0.32 | 0.58 |
| insight_generic | 0.01 | 0.47 | 0.52 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.04 | 0.12 | 0.84 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       161    0.354      0.651

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

