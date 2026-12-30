# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=134 sessions; best trajectory goal_recog 0.33 vs best reference insight_global 0.07 (gap +0.26, p=2.72e-10); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.04 |
| goal_recog | 0.37 |
| insight_generic | 0.03 |
| insight_global | 0.07 |
| predicate_relax | 0.13 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.08 |
| goal_recog | 0.56 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.17 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.39 |
| goal_recog | 0.58 |
| insight_generic | 0.24 |
| insight_global | 0.27 |
| predicate_relax | 0.43 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.24 | 0.30 | 0.26 | 0.34 | 0.50 |
| ('GP', 'current') | 0.05 | 0.07 | 0.05 | 0.06 | 0.08 |
| ('GP', 'goal_recog') | 0.28 | 0.36 | 0.38 | 0.45 | 0.53 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.07 | 0.08 | 0.12 | 0.11 | 0.19 |
| ('GP', 'random') | 0.01 | 0.00 | 0.02 | 0.02 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1219.00 | 0.44 | 0.61 | 0.15 | 0.56 | 0.42 | 0.41 | 1.00 |
| current | 1246.00 | 0.93 | 0.07 | 1.00 | 0.09 | 1.00 | 0.07 | 1.00 |
| goal_recog | 2046.00 | 0.49 | 0.58 | 0.41 | 0.45 | 0.72 | 0.34 | 1.00 |
| insight_generic | 2046.00 | 0.98 | 0.00 | 0.29 | 0.05 | 0.62 | 0.04 | 1.00 |
| insight_global | 2046.00 | 0.96 | 0.00 | 0.29 | 0.07 | 0.62 | 0.06 | 1.00 |
| predicate_relax | 1246.00 | 0.83 | 0.14 | 0.24 | 0.17 | 0.46 | 0.15 | 1.00 |
| random | 2046.00 | 0.99 | 0.02 | 0.78 | 0.01 | 0.78 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.34 | 0.50 |
| current | 0.07 | 0.06 | 0.87 |
| goal_recog | 0.15 | 0.40 | 0.45 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.06 | 0.10 | 0.84 |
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
    GP   NaN       161    0.919      0.684

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

