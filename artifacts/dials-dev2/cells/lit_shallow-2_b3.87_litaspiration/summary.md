# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=103 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.06 (gap +0.23, p=1.6e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.02 |
| goal_recog | 0.35 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.06 |
| goal_recog | 0.56 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.17 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.41 |
| goal_recog | 0.54 |
| insight_generic | 0.23 |
| insight_global | 0.27 |
| predicate_relax | 0.43 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.27 | 0.27 | 0.27 | 0.36 | 0.51 |
| ('GP', 'current') | 0.05 | 0.03 | 0.03 | 0.06 | 0.07 |
| ('GP', 'goal_recog') | 0.27 | 0.32 | 0.36 | 0.44 | 0.53 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.07 | 0.04 | 0.09 | 0.11 | 0.17 |
| ('GP', 'random') | 0.01 | 0.00 | 0.02 | 0.03 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 658.00 | 0.48 | 0.56 | 0.17 | 0.54 | 0.28 | 0.34 | 0.99 |
| current | 674.00 | 0.98 | 0.02 | 1.00 | 0.02 | 1.00 | 0.03 | 1.00 |
| goal_recog | 1187.00 | 0.59 | 0.46 | 0.09 | 0.34 | 0.35 | 0.26 | 1.00 |
| insight_generic | 1187.00 | 0.99 | 0.00 | 0.29 | 0.00 | 0.58 | 0.02 | 1.00 |
| insight_global | 1187.00 | 0.98 | 0.02 | 0.29 | 0.03 | 0.58 | 0.04 | 1.00 |
| predicate_relax | 674.00 | 0.82 | 0.17 | 0.24 | 0.18 | 0.51 | 0.14 | 1.00 |
| random | 1187.00 | 0.99 | 0.01 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.30 | 0.56 |
| current | 0.03 | 0.03 | 0.94 |
| goal_recog | 0.12 | 0.31 | 0.58 |
| insight_generic | 0.00 | 0.42 | 0.58 |
| insight_global | 0.01 | 0.85 | 0.14 |
| predicate_relax | 0.06 | 0.11 | 0.83 |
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
    GP   NaN       161    0.727      0.682

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

