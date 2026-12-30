# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=45 sessions; best trajectory goal_recog 0.17 vs best reference insight_global 0.02 (gap +0.15, p=0.00305); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.11 |
| current | 0.00 |
| goal_recog | 0.18 |
| insight_generic | 0.00 |
| insight_global | 0.02 |
| predicate_relax | 0.04 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.19 |
| current | 0.00 |
| goal_recog | 0.21 |
| insight_generic | 0.00 |
| insight_global | 0.02 |
| predicate_relax | 0.19 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.35 |
| goal_recog | 0.50 |
| insight_generic | 0.20 |
| insight_global | 0.24 |
| predicate_relax | 0.35 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.04 | 0.09 | 0.06 | 0.13 | 0.17 |
| ('GP', 'current') | 0.00 | 0.02 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.13 | 0.19 | 0.15 | 0.19 | 0.19 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'predicate_relax') | 0.00 | 0.13 | 0.06 | 0.11 | 0.19 |
| ('GP', 'random') | 0.00 | 0.02 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 122.00 | 0.66 | 0.40 | 0.24 | 0.28 | 0.34 | 0.18 | 0.99 |
| current | 123.00 | 0.99 | 0.00 | 1.00 | 0.03 | 1.00 | 0.02 | 1.00 |
| goal_recog | 390.00 | 0.85 | 0.16 | 0.27 | 0.15 | 0.60 | 0.16 | 1.00 |
| insight_generic | 390.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.30 | 0.00 | 1.00 |
| insight_global | 390.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.30 | 0.03 | 1.00 |
| predicate_relax | 123.00 | 0.73 | 0.26 | 0.15 | 0.29 | 0.36 | 0.17 | 1.00 |
| random | 390.00 | 1.00 | 0.00 | 0.88 | 0.01 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.44 | 0.47 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.05 | 0.45 | 0.50 |
| insight_generic | 0.00 | 0.56 | 0.44 |
| insight_global | 0.01 | 0.81 | 0.19 |
| predicate_relax | 0.09 | 0.25 | 0.66 |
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
    GP   NaN       161    0.292      0.371

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

