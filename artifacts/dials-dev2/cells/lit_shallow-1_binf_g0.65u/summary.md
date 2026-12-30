# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=21 sessions; best trajectory attention_belief 0.16 vs best reference insight_generic 0.10 (gap +0.07, p=0.142); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.19 |
| current | 0.05 |
| goal_recog | 0.10 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.05 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.07 |
| goal_recog | 0.22 |
| insight_generic | 0.07 |
| insight_global | 0.07 |
| predicate_relax | 0.22 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.32 |
| goal_recog | 0.31 |
| insight_generic | 0.31 |
| insight_global | 0.27 |
| predicate_relax | 0.31 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.37 | 0.37 | 0.33 | 0.30 |
| ('GP', 'current') | 0.15 | 0.15 | 0.11 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.44 | 0.33 | 0.26 | 0.26 | 0.26 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.22 | 0.18 | 0.11 | 0.15 | 0.22 |
| ('GP', 'random') | 0.00 | 0.04 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 130.00 | 0.67 | 0.41 | 0.21 | 0.34 | 0.43 | 0.21 | 1.00 |
| current | 130.00 | 0.93 | 0.03 | 1.00 | 0.08 | 1.00 | 0.09 | 1.00 |
| goal_recog | 186.00 | 0.88 | 0.09 | 0.37 | 0.12 | 0.64 | 0.18 | 1.00 |
| insight_generic | 186.00 | 0.93 | 0.00 | 0.30 | 0.05 | 0.38 | 0.16 | 0.82 |
| insight_global | 186.00 | 0.93 | 0.00 | 0.30 | 0.05 | 0.38 | 0.16 | 0.82 |
| predicate_relax | 130.00 | 0.87 | 0.19 | 0.18 | 0.09 | 0.44 | 0.06 | 1.00 |
| random | 186.00 | 0.97 | 0.02 | 0.79 | 0.03 | 0.79 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.40 | 0.52 |
| current | 0.09 | 0.01 | 0.89 |
| goal_recog | 0.05 | 0.37 | 0.58 |
| insight_generic | 0.03 | 0.40 | 0.57 |
| insight_global | 0.03 | 0.65 | 0.32 |
| predicate_relax | 0.03 | 0.12 | 0.86 |
| random | 0.00 | 0.05 | 0.95 |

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
    GP   NaN       161    0.304      0.314

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

