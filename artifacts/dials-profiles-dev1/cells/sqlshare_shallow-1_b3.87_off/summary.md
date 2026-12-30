# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=23 sessions; best trajectory attention_belief 0.74 vs best reference insight_global 0.22 (gap +0.52, p=0.000854); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.74 |
| current | 0.00 |
| goal_recog | 0.70 |
| insight_generic | 0.17 |
| insight_global | 0.22 |
| predicate_relax | 0.09 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.88 |
| current | 0.00 |
| goal_recog | 0.71 |
| insight_generic | 0.17 |
| insight_global | 0.21 |
| predicate_relax | 0.04 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.56 |
| goal_recog | 0.61 |
| insight_generic | 0.34 |
| insight_global | 0.35 |
| predicate_relax | 0.57 |
| random | 0.42 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.88 | 0.83 | 0.79 | 0.62 | 0.88 |
| ('GP', 'current') | 0.08 | 0.08 | 0.04 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.83 | 0.75 | 0.67 | 0.67 | 0.71 |
| ('GP', 'insight_generic') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'insight_global') | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.08 | 0.04 | 0.04 |
| ('GP', 'random') | 0.04 | 0.04 | 0.04 | 0.08 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 166.00 | 0.39 | 0.55 | 0.22 | 0.57 | 0.31 | 0.48 | 1.00 |
| current | 166.00 | 0.96 | 0.00 | 1.00 | 0.00 | 1.00 | 0.11 | 1.00 |
| goal_recog | 193.00 | 0.64 | 0.42 | 0.24 | 0.29 | 0.34 | 0.38 | 1.00 |
| insight_generic | 193.00 | 0.67 | 0.00 | 0.40 | 0.45 | 0.57 | 0.49 | 1.00 |
| insight_global | 193.00 | 0.67 | 0.00 | 0.40 | 0.45 | 0.57 | 0.50 | 1.00 |
| predicate_relax | 166.00 | 0.75 | 0.26 | 0.46 | 0.30 | 1.00 | 0.22 | 1.00 |
| random | 193.00 | 0.95 | 0.04 | 0.83 | 0.03 | 0.83 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.26 | 0.53 |
| current | 0.11 | 0.00 | 0.89 |
| goal_recog | 0.18 | 0.24 | 0.58 |
| insight_generic | 0.10 | 0.26 | 0.64 |
| insight_global | 0.10 | 0.55 | 0.35 |
| predicate_relax | 0.11 | 0.00 | 0.89 |
| random | 0.01 | 0.01 | 0.98 |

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
    GP   NaN       313    0.134      0.551

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

