# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=69 sessions; best trajectory goal_recog 0.32 vs best reference insight_global 0.07 (gap +0.25, p=8.1e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.16 |
| current | 0.01 |
| goal_recog | 0.33 |
| insight_generic | 0.06 |
| insight_global | 0.07 |
| predicate_relax | 0.07 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.04 |
| goal_recog | 0.40 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.24 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.35 |
| goal_recog | 0.53 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.37 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.22 | 0.24 | 0.25 | 0.34 |
| ('GP', 'current') | 0.04 | 0.06 | 0.06 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.33 | 0.31 | 0.37 | 0.40 | 0.40 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.04 | 0.10 | 0.14 | 0.16 | 0.23 |
| ('GP', 'random') | 0.00 | 0.01 | 0.02 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 266.00 | 0.49 | 0.59 | 0.08 | 0.53 | 0.39 | 0.34 | 0.98 |
| current | 267.00 | 0.91 | 0.04 | 1.00 | 0.14 | 1.00 | 0.13 | 1.00 |
| goal_recog | 495.00 | 0.56 | 0.48 | 0.18 | 0.43 | 0.45 | 0.35 | 1.00 |
| insight_generic | 495.00 | 0.95 | 0.08 | 0.17 | 0.04 | 0.38 | 0.05 | 1.00 |
| insight_global | 495.00 | 0.95 | 0.08 | 0.17 | 0.04 | 0.38 | 0.07 | 1.00 |
| predicate_relax | 267.00 | 0.69 | 0.34 | 0.18 | 0.33 | 0.46 | 0.25 | 1.00 |
| random | 495.00 | 0.99 | 0.01 | 0.85 | 0.02 | 0.85 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.33 | 0.52 |
| current | 0.13 | 0.00 | 0.87 |
| goal_recog | 0.15 | 0.38 | 0.47 |
| insight_generic | 0.01 | 0.52 | 0.47 |
| insight_global | 0.01 | 0.79 | 0.19 |
| predicate_relax | 0.10 | 0.16 | 0.73 |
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
    GP   NaN       161    0.516      0.527

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

