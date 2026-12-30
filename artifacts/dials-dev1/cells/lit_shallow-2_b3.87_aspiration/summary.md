# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=86 sessions; best trajectory goal_recog 0.20 vs best reference insight_global 0.06 (gap +0.14, p=7.59e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.00 |
| goal_recog | 0.22 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.08 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.03 |
| goal_recog | 0.52 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.15 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.40 |
| goal_recog | 0.51 |
| insight_generic | 0.23 |
| insight_global | 0.26 |
| predicate_relax | 0.44 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.09 | 0.14 | 0.25 | 0.30 | 0.41 |
| ('GP', 'current') | 0.01 | 0.01 | 0.02 | 0.02 | 0.03 |
| ('GP', 'goal_recog') | 0.09 | 0.17 | 0.29 | 0.34 | 0.44 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.01 | 0.02 | 0.03 | 0.12 | 0.13 |
| ('GP', 'random') | 0.01 | 0.02 | 0.02 | 0.01 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 435.00 | 0.45 | 0.59 | 0.07 | 0.59 | 0.18 | 0.37 | 1.00 |
| current | 457.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.01 | 1.00 |
| goal_recog | 1086.00 | 0.60 | 0.41 | 0.08 | 0.35 | 0.34 | 0.22 | 1.00 |
| insight_generic | 1086.00 | 0.98 | 0.00 | 0.27 | 0.04 | 0.49 | 0.05 | 1.00 |
| insight_global | 1086.00 | 0.95 | 0.00 | 0.27 | 0.08 | 0.49 | 0.07 | 1.00 |
| predicate_relax | 457.00 | 0.79 | 0.20 | 0.15 | 0.20 | 0.42 | 0.15 | 1.00 |
| random | 1086.00 | 0.98 | 0.02 | 0.96 | 0.01 | 0.96 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.38 | 0.45 |
| current | 0.01 | 0.04 | 0.95 |
| goal_recog | 0.11 | 0.33 | 0.56 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.01 | 0.83 | 0.15 |
| predicate_relax | 0.08 | 0.10 | 0.82 |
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
    GP   NaN       161    0.565      0.679

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

