# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=41 sessions; best trajectory attention_belief 0.29 vs best reference insight_global 0.10 (gap +0.19, p=0.00467); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.05 |
| goal_recog | 0.10 |
| insight_generic | 0.02 |
| insight_global | 0.10 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.04 |
| goal_recog | 0.19 |
| insight_generic | 0.02 |
| insight_global | 0.08 |
| predicate_relax | 0.08 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.32 |
| goal_recog | 0.26 |
| insight_generic | 0.28 |
| insight_global | 0.34 |
| predicate_relax | 0.34 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.54 | 0.42 | 0.35 | 0.38 | 0.31 |
| ('GP', 'current') | 0.10 | 0.06 | 0.02 | 0.06 | 0.04 |
| ('GP', 'goal_recog') | 0.31 | 0.29 | 0.25 | 0.23 | 0.19 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.10 | 0.04 | 0.04 | 0.06 | 0.10 |
| ('GP', 'random') | 0.02 | 0.00 | 0.02 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 346.00 | 0.61 | 0.48 | 0.24 | 0.33 | 0.46 | 0.28 | 1.00 |
| current | 353.00 | 0.96 | 0.00 | 1.00 | 0.03 | 1.00 | 0.06 | 1.00 |
| goal_recog | 498.00 | 0.89 | 0.07 | 0.27 | 0.11 | 0.56 | 0.16 | 1.00 |
| insight_generic | 498.00 | 0.99 | 0.00 | 0.17 | 0.00 | 0.30 | 0.03 | 1.00 |
| insight_global | 498.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.30 | 0.08 | 1.00 |
| predicate_relax | 353.00 | 0.91 | 0.10 | 0.21 | 0.06 | 0.43 | 0.08 | 1.00 |
| random | 498.00 | 0.99 | 0.00 | 0.79 | 0.01 | 0.79 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.45 | 0.45 |
| current | 0.06 | 0.02 | 0.92 |
| goal_recog | 0.06 | 0.42 | 0.52 |
| insight_generic | 0.01 | 0.50 | 0.50 |
| insight_global | 0.03 | 0.75 | 0.22 |
| predicate_relax | 0.02 | 0.09 | 0.89 |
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
    GP   NaN       161    0.379      0.313

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

