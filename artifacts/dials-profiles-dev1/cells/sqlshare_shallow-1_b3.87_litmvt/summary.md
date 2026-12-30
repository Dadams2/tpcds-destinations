# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=21 sessions; best trajectory attention_belief 0.90 vs best reference insight_global 0.24 (gap +0.66, p=0.000607); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.95 |
| current | 0.10 |
| goal_recog | 0.86 |
| insight_generic | 0.19 |
| insight_global | 0.24 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.97 |
| current | 0.07 |
| goal_recog | 0.90 |
| insight_generic | 0.14 |
| insight_global | 0.21 |
| predicate_relax | 0.07 |
| random | 0.10 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.76 |
| current | 0.59 |
| goal_recog | 0.76 |
| insight_generic | 0.31 |
| insight_global | 0.36 |
| predicate_relax | 0.59 |
| random | 0.47 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.90 | 0.90 | 0.97 | 0.97 | 0.97 |
| ('GP', 'current') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.90 | 0.90 | 0.90 | 0.90 | 0.90 |
| ('GP', 'insight_generic') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'insight_global') | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 |
| ('GP', 'predicate_relax') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'random') | 0.03 | 0.03 | 0.07 | 0.10 | 0.10 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 32.00 | 0.07 | 1.00 | 0.22 | 0.88 | 0.38 | 0.88 | 0.79 |
| current | 32.00 | 0.85 | 0.12 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 33.00 | 0.55 | 0.25 | 0.37 | 0.50 | 0.79 | 0.76 | 0.99 |
| insight_generic | 33.00 | 0.88 | 0.00 | 0.37 | 0.12 | 0.71 | 0.15 | 1.00 |
| insight_global | 33.00 | 0.85 | 0.00 | 0.37 | 0.12 | 0.71 | 0.21 | 1.00 |
| predicate_relax | 32.00 | 0.95 | 0.00 | 0.14 | 0.06 | 1.00 | 0.06 | 1.00 |
| random | 33.00 | 1.00 | 0.00 | 0.86 | 0.00 | 0.86 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.41 | 0.26 | 0.33 |
| current | 0.06 | 0.00 | 0.94 |
| goal_recog | 0.36 | 0.27 | 0.37 |
| insight_generic | 0.03 | 0.34 | 0.63 |
| insight_global | 0.04 | 0.79 | 0.17 |
| predicate_relax | 0.03 | 0.00 | 0.97 |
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
    GP   NaN       313    0.163      0.546

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

