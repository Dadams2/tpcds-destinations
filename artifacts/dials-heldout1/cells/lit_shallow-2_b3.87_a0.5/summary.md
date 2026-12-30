# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=147 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.12 (gap +0.16, p=2e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.05 |
| goal_recog | 0.37 |
| insight_generic | 0.08 |
| insight_global | 0.12 |
| predicate_relax | 0.14 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.10 |
| goal_recog | 0.53 |
| insight_generic | 0.07 |
| insight_global | 0.12 |
| predicate_relax | 0.19 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.43 |
| goal_recog | 0.53 |
| insight_generic | 0.27 |
| insight_global | 0.37 |
| predicate_relax | 0.49 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.18 | 0.20 | 0.29 | 0.40 | 0.52 |
| ('GP', 'current') | 0.03 | 0.03 | 0.04 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.23 | 0.31 | 0.36 | 0.43 | 0.52 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.03 | 0.05 | 0.08 | 0.13 | 0.18 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.03 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 532.00 | 0.54 | 0.49 | 0.13 | 0.49 | 0.33 | 0.31 | 0.99 |
| current | 562.00 | 0.93 | 0.04 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| goal_recog | 979.00 | 0.74 | 0.27 | 0.33 | 0.26 | 0.64 | 0.25 | 1.00 |
| insight_generic | 979.00 | 0.95 | 0.02 | 0.40 | 0.07 | 0.70 | 0.06 | 1.00 |
| insight_global | 979.00 | 0.94 | 0.03 | 0.40 | 0.08 | 0.70 | 0.10 | 1.00 |
| predicate_relax | 562.00 | 0.82 | 0.18 | 0.23 | 0.16 | 0.47 | 0.14 | 1.00 |
| random | 979.00 | 0.99 | 0.00 | 0.82 | 0.01 | 0.82 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.53 | 0.34 |
| current | 0.06 | 0.27 | 0.68 |
| goal_recog | 0.12 | 0.53 | 0.36 |
| insight_generic | 0.01 | 0.34 | 0.65 |
| insight_global | 0.02 | 0.66 | 0.32 |
| predicate_relax | 0.06 | 0.28 | 0.66 |
| random | 0.00 | 0.11 | 0.89 |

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
    GP   NaN       321    0.505      0.613

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

