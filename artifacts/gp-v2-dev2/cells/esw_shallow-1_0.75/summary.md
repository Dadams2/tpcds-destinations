# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=30 sessions; best trajectory goal_recog 0.48 vs best reference current 0.06 (gap +0.42, p=2.54e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.07 |
| goal_recog | 0.47 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.17 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.12 |
| goal_recog | 0.62 |
| insight_generic | 0.06 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.34 |
| goal_recog | 0.51 |
| insight_generic | 0.22 |
| insight_global | 0.24 |
| predicate_relax | 0.36 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.56 | 0.38 | 0.31 | 0.28 | 0.47 |
| ('GP', 'current') | 0.12 | 0.09 | 0.09 | 0.06 | 0.09 |
| ('GP', 'goal_recog') | 0.62 | 0.56 | 0.44 | 0.47 | 0.50 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.09 | 0.09 | 0.09 |
| ('GP', 'random') | 0.03 | 0.00 | 0.00 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 289.00 | 0.58 | 0.39 | 0.19 | 0.49 | 0.41 | 0.32 | 1.00 |
| current | 313.00 | 0.95 | 0.06 | 1.00 | 0.04 | 1.00 | 0.05 | 1.00 |
| goal_recog | 558.00 | 0.62 | 0.39 | 0.42 | 0.43 | 0.71 | 0.36 | 1.00 |
| insight_generic | 558.00 | 0.98 | 0.00 | 0.28 | 0.00 | 0.59 | 0.06 | 1.00 |
| insight_global | 558.00 | 0.98 | 0.00 | 0.28 | 0.00 | 0.59 | 0.06 | 1.00 |
| predicate_relax | 313.00 | 0.94 | 0.05 | 0.24 | 0.06 | 0.50 | 0.09 | 1.00 |
| random | 558.00 | 0.99 | 0.01 | 0.90 | 0.01 | 0.90 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.36 | 0.51 |
| current | 0.05 | 0.02 | 0.93 |
| goal_recog | 0.16 | 0.32 | 0.52 |
| insight_generic | 0.01 | 0.35 | 0.64 |
| insight_global | 0.01 | 0.73 | 0.26 |
| predicate_relax | 0.03 | 0.09 | 0.88 |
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
    GP   NaN       229    0.153      0.311

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

