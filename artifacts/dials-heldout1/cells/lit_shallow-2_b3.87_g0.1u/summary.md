# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=103 sessions; best trajectory goal_recog 0.23 vs best reference insight_global 0.09 (gap +0.14, p=0.00261); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.12 |
| current | 0.03 |
| goal_recog | 0.22 |
| insight_generic | 0.07 |
| insight_global | 0.09 |
| predicate_relax | 0.06 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.09 |
| goal_recog | 0.39 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.12 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.35 |
| goal_recog | 0.51 |
| insight_generic | 0.27 |
| insight_global | 0.36 |
| predicate_relax | 0.33 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.16 | 0.19 | 0.24 | 0.22 | 0.38 |
| ('GP', 'current') | 0.03 | 0.04 | 0.07 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.22 | 0.29 | 0.34 | 0.32 | 0.39 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.05 | 0.04 | 0.06 | 0.08 | 0.12 |
| ('GP', 'random') | 0.01 | 0.02 | 0.03 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 428.00 | 0.70 | 0.31 | 0.14 | 0.35 | 0.32 | 0.23 | 0.98 |
| current | 429.00 | 0.92 | 0.07 | 1.00 | 0.07 | 1.00 | 0.05 | 1.00 |
| goal_recog | 806.00 | 0.73 | 0.29 | 0.32 | 0.26 | 0.63 | 0.23 | 1.00 |
| insight_generic | 806.00 | 0.97 | 0.03 | 0.29 | 0.04 | 0.59 | 0.04 | 1.00 |
| insight_global | 806.00 | 0.96 | 0.03 | 0.29 | 0.04 | 0.59 | 0.07 | 1.00 |
| predicate_relax | 429.00 | 0.87 | 0.14 | 0.17 | 0.13 | 0.43 | 0.08 | 1.00 |
| random | 806.00 | 0.99 | 0.00 | 0.87 | 0.01 | 0.87 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.50 | 0.41 |
| current | 0.05 | 0.05 | 0.90 |
| goal_recog | 0.09 | 0.37 | 0.54 |
| insight_generic | 0.01 | 0.35 | 0.64 |
| insight_global | 0.01 | 0.72 | 0.27 |
| predicate_relax | 0.03 | 0.17 | 0.81 |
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
    GP   NaN       321    0.352      0.484

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

