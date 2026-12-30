# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=91 sessions; best trajectory attention_belief 0.42 vs best reference current 0.08 (gap +0.33, p=5e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.08 |
| goal_recog | 0.29 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.23 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.15 |
| goal_recog | 0.47 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.43 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.36 |
| goal_recog | 0.44 |
| insight_generic | 0.27 |
| insight_global | 0.27 |
| predicate_relax | 0.41 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.54 | 0.54 | 0.57 | 0.82 |
| ('GP', 'current') | 0.13 | 0.09 | 0.13 | 0.11 | 0.15 |
| ('GP', 'goal_recog') | 0.50 | 0.39 | 0.43 | 0.40 | 0.47 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.23 | 0.27 | 0.22 | 0.27 | 0.43 |
| ('GP', 'random') | 0.03 | 0.05 | 0.02 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 447.00 | 0.26 | 0.81 | 0.10 | 0.73 | 0.34 | 0.54 | 1.00 |
| current | 455.00 | 0.91 | 0.10 | 1.00 | 0.08 | 1.00 | 0.10 | 1.00 |
| goal_recog | 562.00 | 0.63 | 0.36 | 0.48 | 0.35 | 0.82 | 0.34 | 1.00 |
| insight_generic | 562.00 | 0.95 | 0.04 | 0.29 | 0.06 | 0.51 | 0.06 | 1.00 |
| insight_global | 562.00 | 0.95 | 0.04 | 0.29 | 0.06 | 0.51 | 0.07 | 1.00 |
| predicate_relax | 455.00 | 0.52 | 0.55 | 0.18 | 0.44 | 0.49 | 0.29 | 1.00 |
| random | 562.00 | 0.97 | 0.03 | 0.80 | 0.03 | 0.80 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.31 | 0.46 |
| current | 0.10 | 0.00 | 0.90 |
| goal_recog | 0.18 | 0.30 | 0.53 |
| insight_generic | 0.01 | 0.42 | 0.56 |
| insight_global | 0.01 | 0.80 | 0.18 |
| predicate_relax | 0.21 | 0.04 | 0.75 |
| random | 0.01 | 0.04 | 0.95 |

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
    GP   NaN       161    0.733      0.605

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

