# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=33 sessions; best trajectory goal_recog 0.35 vs best reference current 0.06 (gap +0.28, p=0.000161); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.12 |
| goal_recog | 0.36 |
| insight_generic | 0.06 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.14 |
| goal_recog | 0.51 |
| insight_generic | 0.06 |
| insight_global | 0.06 |
| predicate_relax | 0.23 |
| random | 0.09 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.38 |
| goal_recog | 0.52 |
| insight_generic | 0.25 |
| insight_global | 0.27 |
| predicate_relax | 0.38 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.31 | 0.31 | 0.40 | 0.54 |
| ('GP', 'current') | 0.09 | 0.03 | 0.03 | 0.06 | 0.14 |
| ('GP', 'goal_recog') | 0.46 | 0.31 | 0.29 | 0.43 | 0.46 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.06 | 0.03 | 0.06 | 0.09 | 0.17 |
| ('GP', 'random') | 0.00 | 0.03 | 0.03 | 0.03 | 0.14 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 265.00 | 0.43 | 0.59 | 0.15 | 0.55 | 0.41 | 0.37 | 0.99 |
| current | 268.00 | 0.96 | 0.03 | 1.00 | 0.08 | 1.00 | 0.04 | 1.00 |
| goal_recog | 467.00 | 0.83 | 0.16 | 0.26 | 0.18 | 0.63 | 0.21 | 1.00 |
| insight_generic | 467.00 | 0.89 | 0.16 | 0.30 | 0.08 | 0.61 | 0.05 | 1.00 |
| insight_global | 467.00 | 0.89 | 0.16 | 0.30 | 0.08 | 0.61 | 0.05 | 1.00 |
| predicate_relax | 268.00 | 0.93 | 0.06 | 0.18 | 0.08 | 0.40 | 0.07 | 1.00 |
| random | 467.00 | 0.99 | 0.02 | 0.89 | 0.01 | 0.89 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.30 | 0.51 |
| current | 0.04 | 0.03 | 0.93 |
| goal_recog | 0.09 | 0.30 | 0.60 |
| insight_generic | 0.01 | 0.37 | 0.62 |
| insight_global | 0.01 | 0.72 | 0.27 |
| predicate_relax | 0.04 | 0.08 | 0.88 |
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
    GP   NaN       161     0.23      0.338

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

