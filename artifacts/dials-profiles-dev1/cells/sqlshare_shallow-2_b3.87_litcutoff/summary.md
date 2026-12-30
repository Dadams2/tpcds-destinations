# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=133 sessions; best trajectory goal_recog 0.41 vs best reference insight_global 0.08 (gap +0.33, p=2.14e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.07 |
| goal_recog | 0.56 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.09 |
| goal_recog | 0.58 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.20 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.52 |
| goal_recog | 0.74 |
| insight_generic | 0.25 |
| insight_global | 0.27 |
| predicate_relax | 0.54 |
| random | 0.41 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.21 | 0.19 | 0.17 | 0.33 | 0.49 |
| ('GP', 'current') | 0.02 | 0.01 | 0.02 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.30 | 0.37 | 0.43 | 0.53 | 0.56 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.05 | 0.10 | 0.07 | 0.10 | 0.20 |
| ('GP', 'random') | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1798.00 | 0.30 | 0.74 | 0.16 | 0.74 | 0.29 | 0.48 | 1.00 |
| current | 1822.00 | 0.89 | 0.16 | 1.00 | 0.15 | 1.00 | 0.11 | 1.00 |
| goal_recog | 3520.00 | 0.33 | 0.76 | 0.12 | 0.68 | 0.40 | 0.46 | 1.00 |
| insight_generic | 3520.00 | 0.95 | 0.02 | 0.28 | 0.07 | 0.49 | 0.06 | 1.00 |
| insight_global | 3520.00 | 0.95 | 0.02 | 0.28 | 0.07 | 0.49 | 0.09 | 1.00 |
| predicate_relax | 1822.00 | 0.74 | 0.30 | 0.26 | 0.28 | 1.00 | 0.21 | 1.00 |
| random | 3520.00 | 0.99 | 0.01 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.34 | 0.48 |
| current | 0.11 | 0.03 | 0.86 |
| goal_recog | 0.20 | 0.31 | 0.49 |
| insight_generic | 0.01 | 0.42 | 0.56 |
| insight_global | 0.02 | 0.84 | 0.14 |
| predicate_relax | 0.11 | 0.08 | 0.81 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       313    0.435      0.619

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

