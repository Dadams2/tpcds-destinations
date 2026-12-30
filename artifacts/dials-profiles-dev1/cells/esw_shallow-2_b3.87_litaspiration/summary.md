# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=86 sessions; best trajectory goal_recog 0.47 vs best reference insight_global 0.10 (gap +0.36, p=2.29e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.02 |
| goal_recog | 0.69 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.70 |
| current | 0.06 |
| goal_recog | 0.73 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.23 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.46 |
| goal_recog | 0.77 |
| insight_generic | 0.26 |
| insight_global | 0.31 |
| predicate_relax | 0.49 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.17 | 0.17 | 0.26 | 0.27 | 0.55 |
| ('GP', 'current') | 0.02 | 0.01 | 0.02 | 0.04 | 0.06 |
| ('GP', 'goal_recog') | 0.23 | 0.40 | 0.52 | 0.63 | 0.73 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.04 | 0.05 | 0.08 | 0.10 | 0.16 |
| ('GP', 'random') | 0.04 | 0.00 | 0.02 | 0.01 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 543.00 | 0.24 | 0.88 | 0.08 | 0.81 | 0.23 | 0.51 | 0.99 |
| current | 559.00 | 0.98 | 0.01 | 1.00 | 0.03 | 1.00 | 0.02 | 1.00 |
| goal_recog | 1261.00 | 0.34 | 0.77 | 0.03 | 0.70 | 0.26 | 0.50 | 1.00 |
| insight_generic | 1261.00 | 0.96 | 0.02 | 0.27 | 0.04 | 0.57 | 0.05 | 1.00 |
| insight_global | 1261.00 | 0.92 | 0.07 | 0.27 | 0.11 | 0.57 | 0.09 | 1.00 |
| predicate_relax | 559.00 | 0.78 | 0.19 | 0.27 | 0.25 | 0.53 | 0.17 | 1.00 |
| random | 1261.00 | 0.99 | 0.00 | 0.98 | 0.01 | 0.98 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.25 | 0.35 | 0.40 |
| current | 0.02 | 0.01 | 0.97 |
| goal_recog | 0.24 | 0.30 | 0.46 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.10 | 0.10 | 0.80 |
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
    GP   NaN       313    0.275      0.579

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

