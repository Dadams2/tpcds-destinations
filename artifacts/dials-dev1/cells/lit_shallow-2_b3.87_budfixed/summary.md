# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=48 sessions; best trajectory goal_recog 0.22 vs best reference insight_global 0.02 (gap +0.20, p=0.000888); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.19 |
| current | 0.00 |
| goal_recog | 0.27 |
| insight_generic | 0.00 |
| insight_global | 0.02 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.08 |
| goal_recog | 0.60 |
| insight_generic | 0.00 |
| insight_global | 0.02 |
| predicate_relax | 0.15 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.40 |
| goal_recog | 0.56 |
| insight_generic | 0.21 |
| insight_global | 0.22 |
| predicate_relax | 0.40 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.09 | 0.15 | 0.24 | 0.34 | 0.60 |
| ('GP', 'current') | 0.04 | 0.02 | 0.02 | 0.04 | 0.07 |
| ('GP', 'goal_recog') | 0.11 | 0.17 | 0.32 | 0.41 | 0.60 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'predicate_relax') | 0.04 | 0.02 | 0.02 | 0.07 | 0.15 |
| ('GP', 'random') | 0.00 | 0.04 | 0.04 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 101.00 | 0.36 | 0.64 | 0.34 | 0.68 | 0.38 | 0.42 | 0.97 |
| current | 101.00 | 0.97 | 0.00 | 1.00 | 0.06 | 1.00 | 0.03 | 1.00 |
| goal_recog | 292.00 | 0.61 | 0.42 | 0.51 | 0.45 | 0.75 | 0.23 | 1.00 |
| insight_generic | 292.00 | 1.00 | 0.00 | 0.18 | 0.00 | 0.59 | 0.00 | 1.00 |
| insight_global | 292.00 | 0.99 | 0.00 | 0.18 | 0.02 | 0.59 | 0.01 | 1.00 |
| predicate_relax | 101.00 | 0.95 | 0.04 | 0.28 | 0.04 | 0.78 | 0.07 | 1.00 |
| random | 292.00 | 0.98 | 0.03 | 0.90 | 0.01 | 0.90 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.44 | 0.39 |
| current | 0.03 | 0.04 | 0.93 |
| goal_recog | 0.11 | 0.31 | 0.57 |
| insight_generic | 0.00 | 0.46 | 0.54 |
| insight_global | 0.00 | 0.83 | 0.17 |
| predicate_relax | 0.02 | 0.09 | 0.89 |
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
    GP   NaN       161    0.329      0.672

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

