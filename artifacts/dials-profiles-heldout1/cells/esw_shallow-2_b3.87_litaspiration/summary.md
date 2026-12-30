# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=94 sessions; best trajectory goal_recog 0.41 vs best reference insight_global 0.11 (gap +0.30, p=1.68e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.03 |
| goal_recog | 0.65 |
| insight_generic | 0.05 |
| insight_global | 0.11 |
| predicate_relax | 0.12 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.04 |
| goal_recog | 0.74 |
| insight_generic | 0.05 |
| insight_global | 0.11 |
| predicate_relax | 0.22 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.46 |
| goal_recog | 0.78 |
| insight_generic | 0.21 |
| insight_global | 0.31 |
| predicate_relax | 0.47 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.11 | 0.20 | 0.20 | 0.21 | 0.46 |
| ('GP', 'current') | 0.01 | 0.03 | 0.01 | 0.02 | 0.04 |
| ('GP', 'goal_recog') | 0.19 | 0.31 | 0.45 | 0.56 | 0.71 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.02 | 0.05 | 0.06 | 0.07 | 0.17 |
| ('GP', 'random') | 0.02 | 0.02 | 0.00 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 580.00 | 0.37 | 0.72 | 0.18 | 0.68 | 0.28 | 0.40 | 0.98 |
| current | 591.00 | 0.95 | 0.09 | 1.00 | 0.04 | 1.00 | 0.04 | 1.00 |
| goal_recog | 1354.00 | 0.35 | 0.80 | 0.04 | 0.63 | 0.19 | 0.42 | 1.00 |
| insight_generic | 1354.00 | 0.95 | 0.04 | 0.30 | 0.06 | 0.45 | 0.05 | 1.00 |
| insight_global | 1354.00 | 0.92 | 0.04 | 0.30 | 0.10 | 0.45 | 0.12 | 1.00 |
| predicate_relax | 591.00 | 0.78 | 0.24 | 0.26 | 0.23 | 0.58 | 0.16 | 0.99 |
| random | 1354.00 | 0.99 | 0.01 | 0.97 | 0.00 | 0.97 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.36 | 0.45 |
| current | 0.04 | 0.02 | 0.94 |
| goal_recog | 0.18 | 0.36 | 0.46 |
| insight_generic | 0.01 | 0.38 | 0.61 |
| insight_global | 0.04 | 0.87 | 0.10 |
| predicate_relax | 0.07 | 0.12 | 0.82 |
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
    GP   NaN       290    0.324      0.574

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

