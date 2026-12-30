# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=40 sessions; best trajectory attention_belief 0.29 vs best reference insight_global 0.10 (gap +0.19, p=0.000907); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.03 |
| goal_recog | 0.12 |
| insight_generic | 0.03 |
| insight_global | 0.10 |
| predicate_relax | 0.05 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.04 |
| goal_recog | 0.16 |
| insight_generic | 0.02 |
| insight_global | 0.11 |
| predicate_relax | 0.13 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.33 |
| goal_recog | 0.30 |
| insight_generic | 0.26 |
| insight_global | 0.30 |
| predicate_relax | 0.35 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.49 | 0.38 | 0.24 | 0.24 | 0.29 |
| ('GP', 'current') | 0.07 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'goal_recog') | 0.29 | 0.29 | 0.16 | 0.13 | 0.13 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.07 | 0.07 | 0.04 | 0.09 | 0.09 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 242.00 | 0.61 | 0.42 | 0.22 | 0.27 | 0.47 | 0.26 | 0.99 |
| current | 261.00 | 0.98 | 0.01 | 1.00 | 0.01 | 1.00 | 0.02 | 1.00 |
| goal_recog | 337.00 | 0.72 | 0.26 | 0.17 | 0.24 | 0.56 | 0.22 | 1.00 |
| insight_generic | 337.00 | 0.99 | 0.00 | 0.30 | 0.00 | 0.38 | 0.01 | 1.00 |
| insight_global | 337.00 | 0.98 | 0.00 | 0.30 | 0.01 | 0.38 | 0.04 | 1.00 |
| predicate_relax | 261.00 | 0.94 | 0.05 | 0.20 | 0.03 | 0.43 | 0.07 | 1.00 |
| random | 337.00 | 0.98 | 0.01 | 0.79 | 0.01 | 0.79 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.53 | 0.38 |
| current | 0.02 | 0.04 | 0.94 |
| goal_recog | 0.06 | 0.39 | 0.55 |
| insight_generic | 0.00 | 0.49 | 0.51 |
| insight_global | 0.01 | 0.79 | 0.21 |
| predicate_relax | 0.02 | 0.17 | 0.82 |
| random | 0.00 | 0.04 | 0.95 |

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
    GP   NaN       161    0.391      0.301

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

