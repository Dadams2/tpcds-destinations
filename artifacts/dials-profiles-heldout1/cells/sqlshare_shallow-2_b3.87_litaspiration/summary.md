# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=75 sessions; best trajectory goal_recog 0.29 vs best reference insight_generic 0.04 (gap +0.25, p=9.04e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.07 |
| goal_recog | 0.44 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.13 |
| random | 0.07 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.08 |
| goal_recog | 0.55 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.16 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.51 |
| goal_recog | 0.67 |
| insight_generic | 0.19 |
| insight_global | 0.25 |
| predicate_relax | 0.54 |
| random | 0.45 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.10 | 0.18 | 0.18 | 0.30 | 0.49 |
| ('GP', 'current') | 0.03 | 0.03 | 0.01 | 0.05 | 0.08 |
| ('GP', 'goal_recog') | 0.18 | 0.20 | 0.33 | 0.42 | 0.54 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.03 | 0.03 | 0.07 | 0.05 | 0.13 |
| ('GP', 'random') | 0.00 | 0.00 | 0.01 | 0.01 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 477.00 | 0.40 | 0.65 | 0.16 | 0.62 | 0.20 | 0.38 | 0.98 |
| current | 479.00 | 0.96 | 0.05 | 1.00 | 0.03 | 1.00 | 0.02 | 1.00 |
| goal_recog | 1050.00 | 0.56 | 0.48 | 0.10 | 0.44 | 0.40 | 0.30 | 1.00 |
| insight_generic | 1050.00 | 0.98 | 0.00 | 0.23 | 0.00 | 0.43 | 0.06 | 1.00 |
| insight_global | 1050.00 | 0.98 | 0.00 | 0.23 | 0.00 | 0.43 | 0.06 | 1.00 |
| predicate_relax | 479.00 | 0.88 | 0.18 | 0.41 | 0.14 | 1.00 | 0.07 | 1.00 |
| random | 1050.00 | 0.99 | 0.01 | 0.98 | 0.01 | 0.98 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.32 | 0.50 |
| current | 0.02 | 0.01 | 0.97 |
| goal_recog | 0.14 | 0.26 | 0.60 |
| insight_generic | 0.01 | 0.38 | 0.61 |
| insight_global | 0.01 | 0.92 | 0.07 |
| predicate_relax | 0.07 | 0.08 | 0.85 |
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
    GP   NaN       290    0.262      0.661

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

