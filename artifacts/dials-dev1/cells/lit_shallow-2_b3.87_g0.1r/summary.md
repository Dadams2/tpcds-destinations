# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=45 sessions; best trajectory goal_recog 0.17 vs best reference insight_global 0.11 (gap +0.05, p=0.433); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.04 |
| current | 0.00 |
| goal_recog | 0.16 |
| insight_generic | 0.04 |
| insight_global | 0.11 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.04 |
| goal_recog | 0.36 |
| insight_generic | 0.04 |
| insight_global | 0.10 |
| predicate_relax | 0.08 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.35 |
| goal_recog | 0.42 |
| insight_generic | 0.27 |
| insight_global | 0.32 |
| predicate_relax | 0.36 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.14 | 0.16 | 0.20 | 0.24 |
| ('GP', 'current') | 0.02 | 0.02 | 0.02 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.12 | 0.22 | 0.24 | 0.28 | 0.32 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.04 | 0.04 | 0.02 | 0.08 | 0.08 |
| ('GP', 'random') | 0.02 | 0.00 | 0.02 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 232.00 | 0.77 | 0.22 | 0.24 | 0.26 | 0.36 | 0.16 | 0.97 |
| current | 241.00 | 0.99 | 0.02 | 1.00 | 0.03 | 1.00 | 0.01 | 1.00 |
| goal_recog | 521.00 | 0.78 | 0.23 | 0.16 | 0.23 | 0.55 | 0.19 | 1.00 |
| insight_generic | 521.00 | 0.97 | 0.00 | 0.17 | 0.00 | 0.30 | 0.06 | 1.00 |
| insight_global | 521.00 | 0.96 | 0.00 | 0.17 | 0.00 | 0.30 | 0.10 | 1.00 |
| predicate_relax | 241.00 | 0.93 | 0.08 | 0.16 | 0.07 | 0.36 | 0.07 | 1.00 |
| random | 521.00 | 0.99 | 0.01 | 0.88 | 0.01 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.52 | 0.42 |
| current | 0.01 | 0.09 | 0.90 |
| goal_recog | 0.07 | 0.40 | 0.53 |
| insight_generic | 0.01 | 0.52 | 0.47 |
| insight_global | 0.03 | 0.86 | 0.11 |
| predicate_relax | 0.02 | 0.17 | 0.80 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       161    0.311      0.454

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

