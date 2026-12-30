# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=109 sessions; best trajectory goal_recog 0.25 vs best reference insight_global 0.06 (gap +0.19, p=1.56e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.00 |
| goal_recog | 0.38 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.20 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.04 |
| goal_recog | 0.50 |
| insight_generic | 0.04 |
| insight_global | 0.06 |
| predicate_relax | 0.39 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.42 |
| goal_recog | 0.59 |
| insight_generic | 0.26 |
| insight_global | 0.27 |
| predicate_relax | 0.47 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.05 | 0.11 | 0.18 | 0.24 | 0.49 |
| ('GP', 'current') | 0.00 | 0.00 | 0.03 | 0.01 | 0.03 |
| ('GP', 'goal_recog') | 0.08 | 0.20 | 0.32 | 0.39 | 0.50 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.00 | 0.06 | 0.11 | 0.18 | 0.34 |
| ('GP', 'random') | 0.01 | 0.00 | 0.03 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 479.00 | 0.31 | 0.82 | 0.09 | 0.68 | 0.23 | 0.42 | 0.99 |
| current | 479.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.01 | 1.00 |
| goal_recog | 1280.00 | 0.61 | 0.47 | 0.08 | 0.41 | 0.36 | 0.27 | 1.00 |
| insight_generic | 1280.00 | 0.96 | 0.04 | 0.27 | 0.04 | 0.60 | 0.05 | 1.00 |
| insight_global | 1280.00 | 0.95 | 0.04 | 0.27 | 0.06 | 0.60 | 0.07 | 1.00 |
| predicate_relax | 479.00 | 0.46 | 0.61 | 0.16 | 0.53 | 0.44 | 0.34 | 1.00 |
| random | 1280.00 | 0.98 | 0.02 | 0.96 | 0.01 | 0.96 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.31 | 0.51 |
| current | 0.01 | 0.02 | 0.97 |
| goal_recog | 0.12 | 0.43 | 0.45 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.01 | 0.81 | 0.17 |
| predicate_relax | 0.18 | 0.10 | 0.72 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       161    0.708      0.727

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

