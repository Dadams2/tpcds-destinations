# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=81 sessions; best trajectory goal_recog 0.34 vs best reference insight_generic 0.05 (gap +0.29, p=1.87e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.02 |
| goal_recog | 0.48 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.07 |
| goal_recog | 0.62 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.30 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.40 |
| goal_recog | 0.65 |
| insight_generic | 0.28 |
| insight_global | 0.29 |
| predicate_relax | 0.44 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.23 | 0.24 | 0.31 | 0.41 | 0.57 |
| ('GP', 'current') | 0.02 | 0.02 | 0.04 | 0.06 | 0.07 |
| ('GP', 'goal_recog') | 0.24 | 0.27 | 0.43 | 0.53 | 0.62 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.02 | 0.06 | 0.12 | 0.25 | 0.30 |
| ('GP', 'random') | 0.00 | 0.01 | 0.02 | 0.03 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 213.00 | 0.19 | 0.91 | 0.08 | 0.82 | 0.35 | 0.56 | 1.00 |
| current | 217.00 | 0.90 | 0.13 | 1.00 | 0.09 | 1.00 | 0.07 | 1.00 |
| goal_recog | 455.00 | 0.42 | 0.68 | 0.29 | 0.53 | 0.66 | 0.40 | 1.00 |
| insight_generic | 455.00 | 0.95 | 0.09 | 0.19 | 0.05 | 0.37 | 0.05 | 1.00 |
| insight_global | 455.00 | 0.95 | 0.09 | 0.19 | 0.05 | 0.37 | 0.05 | 1.00 |
| predicate_relax | 217.00 | 0.49 | 0.59 | 0.32 | 0.54 | 1.00 | 0.31 | 1.00 |
| random | 455.00 | 0.97 | 0.03 | 0.87 | 0.02 | 0.87 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.34 | 0.42 |
| current | 0.07 | 0.01 | 0.92 |
| goal_recog | 0.20 | 0.39 | 0.41 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.01 | 0.85 | 0.14 |
| predicate_relax | 0.22 | 0.07 | 0.70 |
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
    GP   NaN       161    0.596      0.714

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

