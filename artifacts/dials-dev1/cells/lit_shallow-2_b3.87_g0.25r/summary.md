# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=33 sessions; best trajectory goal_recog 0.10 vs best reference insight_global 0.06 (gap +0.04, p=0.578); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.06 |
| current | 0.00 |
| goal_recog | 0.09 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.03 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.08 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.35 |
| goal_recog | 0.42 |
| insight_generic | 0.24 |
| insight_global | 0.28 |
| predicate_relax | 0.36 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.06 | 0.08 | 0.14 | 0.19 | 0.25 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.03 | 0.03 |
| ('GP', 'goal_recog') | 0.06 | 0.14 | 0.17 | 0.19 | 0.25 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.03 | 0.08 |
| ('GP', 'random') | 0.03 | 0.00 | 0.06 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 106.00 | 0.80 | 0.23 | 0.16 | 0.11 | 0.34 | 0.10 | 0.99 |
| current | 109.00 | 0.99 | 0.04 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 339.00 | 0.98 | 0.00 | 0.37 | 0.01 | 0.60 | 0.04 | 1.00 |
| insight_generic | 339.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.30 | 0.00 | 1.00 |
| insight_global | 339.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.30 | 0.03 | 1.00 |
| predicate_relax | 109.00 | 0.99 | 0.00 | 0.13 | 0.00 | 0.35 | 0.04 | 1.00 |
| random | 339.00 | 0.98 | 0.04 | 0.88 | 0.02 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.61 | 0.32 |
| current | 0.01 | 0.08 | 0.91 |
| goal_recog | 0.03 | 0.39 | 0.58 |
| insight_generic | 0.00 | 0.56 | 0.44 |
| insight_global | 0.01 | 0.82 | 0.17 |
| predicate_relax | 0.01 | 0.19 | 0.80 |
| random | 0.00 | 0.02 | 0.97 |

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
    GP   NaN       161    0.224      0.373

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

