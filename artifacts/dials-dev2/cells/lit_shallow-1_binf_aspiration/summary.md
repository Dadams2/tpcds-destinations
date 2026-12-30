# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=123 sessions; best trajectory attention_belief 0.36 vs best reference insight_global 0.09 (gap +0.28, p=4.44e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.07 |
| goal_recog | 0.21 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.20 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.12 |
| goal_recog | 0.36 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.40 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.35 |
| goal_recog | 0.42 |
| insight_generic | 0.27 |
| insight_global | 0.29 |
| predicate_relax | 0.42 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.41 | 0.42 | 0.48 | 0.49 | 0.66 |
| ('GP', 'current') | 0.10 | 0.11 | 0.11 | 0.10 | 0.12 |
| ('GP', 'goal_recog') | 0.37 | 0.30 | 0.35 | 0.31 | 0.36 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.22 | 0.24 | 0.20 | 0.26 | 0.35 |
| ('GP', 'random') | 0.01 | 0.06 | 0.02 | 0.04 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1077.00 | 0.34 | 0.78 | 0.16 | 0.64 | 0.35 | 0.48 | 1.00 |
| current | 1119.00 | 0.92 | 0.10 | 1.00 | 0.09 | 1.00 | 0.08 | 1.00 |
| goal_recog | 1391.00 | 0.75 | 0.29 | 0.34 | 0.20 | 0.65 | 0.22 | 1.00 |
| insight_generic | 1391.00 | 0.97 | 0.02 | 0.32 | 0.05 | 0.57 | 0.04 | 1.00 |
| insight_global | 1391.00 | 0.93 | 0.02 | 0.32 | 0.11 | 0.57 | 0.10 | 1.00 |
| predicate_relax | 1119.00 | 0.59 | 0.42 | 0.17 | 0.36 | 0.45 | 0.25 | 1.00 |
| random | 1391.00 | 0.98 | 0.02 | 0.78 | 0.03 | 0.78 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.36 | 0.42 |
| current | 0.08 | 0.04 | 0.88 |
| goal_recog | 0.11 | 0.40 | 0.49 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.03 | 0.80 | 0.17 |
| predicate_relax | 0.17 | 0.09 | 0.75 |
| random | 0.00 | 0.04 | 0.95 |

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
    GP   NaN       161    0.969      0.638

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

