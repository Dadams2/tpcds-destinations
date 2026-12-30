# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=79 sessions; best trajectory goal_recog 0.15 vs best reference insight_global 0.10 (gap +0.05, p=0.206); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.13 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.01 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.06 |
| current | 0.01 |
| goal_recog | 0.15 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.04 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.23 |
| goal_recog | 0.37 |
| insight_generic | 0.29 |
| insight_global | 0.30 |
| predicate_relax | 0.26 |
| random | 0.21 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.03 | 0.03 | 0.06 | 0.03 | 0.05 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 |
| ('GP', 'goal_recog') | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 |
| ('GP', 'insight_generic') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.01 | 0.03 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 790.00 | 0.89 | 0.16 | 0.18 | 0.13 | 0.33 | 0.07 | 0.99 |
| current | 826.00 | 0.99 | 0.01 | 1.00 | 0.01 | 1.00 | 0.01 | 1.00 |
| goal_recog | 2311.00 | 0.91 | 0.09 | 0.16 | 0.10 | 0.36 | 0.12 | 1.00 |
| insight_generic | 2311.00 | 0.92 | 0.06 | 0.28 | 0.06 | 0.36 | 0.10 | 1.00 |
| insight_global | 2311.00 | 0.90 | 0.06 | 0.28 | 0.09 | 0.36 | 0.12 | 1.00 |
| predicate_relax | 826.00 | 0.97 | 0.02 | 0.26 | 0.03 | 0.52 | 0.03 | 1.00 |
| random | 2311.00 | 1.00 | 0.00 | 0.92 | 0.00 | 0.92 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.03 | 0.56 | 0.42 |
| current | 0.01 | 0.02 | 0.97 |
| goal_recog | 0.06 | 0.47 | 0.48 |
| insight_generic | 0.02 | 0.46 | 0.52 |
| insight_global | 0.03 | 0.79 | 0.18 |
| predicate_relax | 0.01 | 0.15 | 0.84 |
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
    GP   NaN       313    0.252      0.206

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

