# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=49 sessions; best trajectory attention_belief 0.47 vs best reference current 0.11 (gap +0.36, p=6.75e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.10 |
| goal_recog | 0.47 |
| insight_generic | 0.04 |
| insight_global | 0.10 |
| predicate_relax | 0.18 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.13 |
| goal_recog | 0.56 |
| insight_generic | 0.03 |
| insight_global | 0.08 |
| predicate_relax | 0.21 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.42 |
| goal_recog | 0.54 |
| insight_generic | 0.25 |
| insight_global | 0.29 |
| predicate_relax | 0.52 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.54 | 0.56 | 0.64 | 0.62 | 0.76 |
| ('GP', 'current') | 0.11 | 0.10 | 0.10 | 0.13 | 0.13 |
| ('GP', 'goal_recog') | 0.48 | 0.44 | 0.49 | 0.48 | 0.56 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.13 | 0.16 | 0.16 | 0.19 | 0.21 |
| ('GP', 'random') | 0.02 | 0.03 | 0.05 | 0.06 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 290.00 | 0.49 | 0.56 | 0.19 | 0.52 | 0.46 | 0.36 | 1.00 |
| current | 322.00 | 0.88 | 0.10 | 1.00 | 0.15 | 1.00 | 0.09 | 1.00 |
| goal_recog | 363.00 | 0.77 | 0.21 | 0.19 | 0.20 | 0.49 | 0.27 | 1.00 |
| insight_generic | 363.00 | 0.98 | 0.00 | 0.18 | 0.00 | 0.30 | 0.05 | 1.00 |
| insight_global | 363.00 | 0.97 | 0.00 | 0.18 | 0.01 | 0.30 | 0.08 | 1.00 |
| predicate_relax | 322.00 | 0.75 | 0.20 | 0.23 | 0.20 | 0.89 | 0.23 | 1.00 |
| random | 363.00 | 0.97 | 0.02 | 0.75 | 0.03 | 0.75 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.62 | 0.25 |
| current | 0.09 | 0.42 | 0.49 |
| goal_recog | 0.12 | 0.60 | 0.28 |
| insight_generic | 0.01 | 0.50 | 0.49 |
| insight_global | 0.01 | 0.82 | 0.17 |
| predicate_relax | 0.08 | 0.42 | 0.50 |
| random | 0.00 | 0.27 | 0.73 |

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
    GP   NaN       161    0.553      0.509

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

