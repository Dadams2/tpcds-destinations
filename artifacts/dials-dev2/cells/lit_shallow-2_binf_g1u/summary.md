# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=10 sessions; best trajectory goal_recog 0.18 vs best reference insight_generic 0.20 (gap -0.02, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.10 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.10 |
| current | 0.00 |
| goal_recog | 0.10 |
| insight_generic | 0.20 |
| insight_global | 0.20 |
| predicate_relax | 0.10 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.33 |
| goal_recog | 0.35 |
| insight_generic | 0.38 |
| insight_global | 0.39 |
| predicate_relax | 0.27 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.30 | 0.20 | 0.00 | 0.00 | 0.10 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.40 | 0.20 | 0.10 | 0.10 | 0.10 |
| ('GP', 'insight_generic') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| ('GP', 'insight_global') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 66.00 | 0.88 | 0.06 | 0.08 | 0.12 | 0.32 | 0.09 | 0.82 |
| current | 69.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 122.00 | 0.97 | 0.00 | 0.10 | 0.00 | 0.43 | 0.10 | 0.96 |
| insight_generic | 122.00 | 0.60 | 0.43 | 0.30 | 0.29 | 0.52 | 0.19 | 1.00 |
| insight_global | 122.00 | 0.60 | 0.43 | 0.30 | 0.29 | 0.52 | 0.19 | 1.00 |
| predicate_relax | 69.00 | 1.00 | 0.00 | 0.20 | 0.00 | 0.45 | 0.00 | 1.00 |
| random | 122.00 | 0.99 | 0.00 | 0.85 | 0.00 | 0.85 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.02 | 0.62 | 0.36 |
| current | 0.00 | 0.20 | 0.80 |
| goal_recog | 0.03 | 0.50 | 0.48 |
| insight_generic | 0.04 | 0.51 | 0.45 |
| insight_global | 0.04 | 0.67 | 0.29 |
| predicate_relax | 0.00 | 0.35 | 0.65 |
| random | 0.00 | 0.08 | 0.92 |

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
    GP   NaN       161    0.062      0.198

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

