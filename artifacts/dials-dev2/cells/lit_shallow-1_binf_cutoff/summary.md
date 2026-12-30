# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=82 sessions; best trajectory attention_belief 0.42 vs best reference current 0.08 (gap +0.34, p=1.6e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.06 |
| goal_recog | 0.18 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.20 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.72 |
| current | 0.13 |
| goal_recog | 0.34 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.39 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.35 |
| goal_recog | 0.43 |
| insight_generic | 0.29 |
| insight_global | 0.29 |
| predicate_relax | 0.41 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.58 | 0.49 | 0.55 | 0.52 | 0.65 |
| ('GP', 'current') | 0.14 | 0.14 | 0.11 | 0.11 | 0.13 |
| ('GP', 'goal_recog') | 0.51 | 0.29 | 0.33 | 0.31 | 0.33 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.30 | 0.27 | 0.19 | 0.25 | 0.35 |
| ('GP', 'random') | 0.02 | 0.07 | 0.03 | 0.03 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 709.00 | 0.31 | 0.79 | 0.14 | 0.68 | 0.35 | 0.54 | 1.00 |
| current | 733.00 | 0.91 | 0.11 | 1.00 | 0.10 | 1.00 | 0.08 | 1.00 |
| goal_recog | 901.00 | 0.77 | 0.25 | 0.52 | 0.18 | 0.77 | 0.22 | 1.00 |
| insight_generic | 901.00 | 0.98 | 0.03 | 0.30 | 0.02 | 0.54 | 0.02 | 1.00 |
| insight_global | 901.00 | 0.93 | 0.03 | 0.30 | 0.09 | 0.54 | 0.10 | 1.00 |
| predicate_relax | 733.00 | 0.58 | 0.49 | 0.18 | 0.36 | 0.48 | 0.25 | 1.00 |
| random | 901.00 | 0.97 | 0.03 | 0.77 | 0.03 | 0.77 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.37 | 0.38 |
| current | 0.08 | 0.03 | 0.90 |
| goal_recog | 0.10 | 0.39 | 0.51 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.04 | 0.79 | 0.18 |
| predicate_relax | 0.17 | 0.08 | 0.74 |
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
    GP   NaN       161    0.714      0.589

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

