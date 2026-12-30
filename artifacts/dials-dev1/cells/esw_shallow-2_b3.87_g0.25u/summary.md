# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=35 sessions; best trajectory goal_recog 0.19 vs best reference insight_global 0.11 (gap +0.08, p=0.159); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.09 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.09 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.26 |
| goal_recog | 0.38 |
| insight_generic | 0.25 |
| insight_global | 0.29 |
| predicate_relax | 0.26 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.03 | 0.03 | 0.09 | 0.03 | 0.03 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.20 | 0.26 | 0.26 | 0.20 | 0.09 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 449.00 | 0.90 | 0.12 | 0.17 | 0.12 | 0.34 | 0.07 | 0.99 |
| current | 462.00 | 0.98 | 0.03 | 1.00 | 0.01 | 1.00 | 0.02 | 1.00 |
| goal_recog | 1270.00 | 0.89 | 0.06 | 0.10 | 0.12 | 0.36 | 0.16 | 1.00 |
| insight_generic | 1270.00 | 0.96 | 0.00 | 0.29 | 0.07 | 0.59 | 0.05 | 1.00 |
| insight_global | 1270.00 | 0.92 | 0.10 | 0.29 | 0.11 | 0.59 | 0.09 | 1.00 |
| predicate_relax | 462.00 | 0.98 | 0.01 | 0.23 | 0.02 | 0.51 | 0.03 | 1.00 |
| random | 1270.00 | 1.00 | 0.00 | 0.93 | 0.00 | 0.93 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.02 | 0.56 | 0.42 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.05 | 0.50 | 0.44 |
| insight_generic | 0.01 | 0.37 | 0.62 |
| insight_global | 0.02 | 0.83 | 0.15 |
| predicate_relax | 0.01 | 0.15 | 0.84 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       161    0.217      0.183

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

