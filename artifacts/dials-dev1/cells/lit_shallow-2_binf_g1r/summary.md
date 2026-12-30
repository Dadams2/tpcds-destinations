# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=34 sessions; best trajectory goal_recog 0.08 vs best reference insight_global 0.09 (gap -0.01, p=0.859); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.06 |
| insight_generic | 0.03 |
| insight_global | 0.09 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.06 |
| insight_generic | 0.03 |
| insight_global | 0.09 |
| predicate_relax | 0.03 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.31 |
| goal_recog | 0.37 |
| insight_generic | 0.25 |
| insight_global | 0.30 |
| predicate_relax | 0.33 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.06 | 0.06 | 0.03 | 0.03 | 0.03 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.14 | 0.11 | 0.09 | 0.09 | 0.06 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.03 | 0.00 | 0.03 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 134.00 | 0.99 | 0.00 | 0.18 | 0.01 | 0.32 | 0.01 | 0.99 |
| current | 135.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 346.00 | 0.99 | 0.00 | 0.24 | 0.00 | 0.58 | 0.03 | 0.99 |
| insight_generic | 346.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.38 | 0.01 | 1.00 |
| insight_global | 346.00 | 0.99 | 0.00 | 0.17 | 0.00 | 0.38 | 0.06 | 1.00 |
| predicate_relax | 135.00 | 0.89 | 0.18 | 0.23 | 0.12 | 0.44 | 0.07 | 1.00 |
| random | 346.00 | 1.00 | 0.00 | 0.88 | 0.00 | 0.88 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.00 | 0.63 | 0.37 |
| current | 0.00 | 0.02 | 0.98 |
| goal_recog | 0.01 | 0.49 | 0.50 |
| insight_generic | 0.00 | 0.53 | 0.47 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.02 | 0.34 | 0.64 |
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
    GP   NaN       161    0.217      0.205

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

