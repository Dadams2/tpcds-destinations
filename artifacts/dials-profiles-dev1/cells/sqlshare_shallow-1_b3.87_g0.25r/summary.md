# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=15 sessions; best trajectory goal_recog 0.60 vs best reference insight_generic 0.07 (gap +0.53, p=0.0022); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.00 |
| goal_recog | 0.53 |
| insight_generic | 0.07 |
| insight_global | 0.07 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.00 |
| goal_recog | 0.56 |
| insight_generic | 0.06 |
| insight_global | 0.06 |
| predicate_relax | 0.00 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.47 |
| goal_recog | 0.56 |
| insight_generic | 0.24 |
| insight_global | 0.26 |
| predicate_relax | 0.49 |
| random | 0.39 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.81 | 0.69 | 0.62 | 0.50 | 0.62 |
| ('GP', 'current') | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.88 | 0.69 | 0.56 | 0.56 | 0.56 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 71.00 | 0.57 | 0.33 | 0.22 | 0.50 | 0.36 | 0.42 | 0.99 |
| current | 72.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.03 | 1.00 |
| goal_recog | 104.00 | 0.93 | 0.00 | 0.08 | 0.06 | 0.43 | 0.29 | 0.98 |
| insight_generic | 104.00 | 0.87 | 0.00 | 0.40 | 0.15 | 0.70 | 0.19 | 1.00 |
| insight_global | 104.00 | 0.87 | 0.00 | 0.40 | 0.15 | 0.70 | 0.19 | 1.00 |
| predicate_relax | 72.00 | 1.00 | 0.00 | 0.21 | 0.00 | 1.00 | 0.03 | 1.00 |
| random | 104.00 | 0.93 | 0.08 | 0.83 | 0.04 | 0.83 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.47 | 0.32 |
| current | 0.03 | 0.01 | 0.96 |
| goal_recog | 0.11 | 0.32 | 0.57 |
| insight_generic | 0.04 | 0.36 | 0.61 |
| insight_global | 0.04 | 0.71 | 0.26 |
| predicate_relax | 0.01 | 0.09 | 0.90 |
| random | 0.01 | 0.02 | 0.97 |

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
    GP   NaN       313    0.109      0.387

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

