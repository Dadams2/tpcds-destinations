# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=66 sessions; best trajectory goal_recog 0.41 vs best reference current 0.03 (gap +0.37, p=5.09e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.03 |
| goal_recog | 0.38 |
| insight_generic | 0.02 |
| insight_global | 0.03 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.10 |
| goal_recog | 0.59 |
| insight_generic | 0.01 |
| insight_global | 0.03 |
| predicate_relax | 0.16 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.39 |
| goal_recog | 0.59 |
| insight_generic | 0.21 |
| insight_global | 0.22 |
| predicate_relax | 0.42 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.44 | 0.42 | 0.40 | 0.41 | 0.54 |
| ('GP', 'current') | 0.09 | 0.09 | 0.05 | 0.07 | 0.10 |
| ('GP', 'goal_recog') | 0.47 | 0.51 | 0.45 | 0.47 | 0.56 |
| ('GP', 'insight_generic') | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.14 | 0.14 | 0.17 |
| ('GP', 'random') | 0.01 | 0.00 | 0.03 | 0.03 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 558.00 | 0.44 | 0.55 | 0.14 | 0.55 | 0.37 | 0.46 | 0.99 |
| current | 566.00 | 0.95 | 0.00 | 1.00 | 0.09 | 1.00 | 0.06 | 1.00 |
| goal_recog | 760.00 | 0.42 | 0.64 | 0.24 | 0.49 | 0.59 | 0.46 | 1.00 |
| insight_generic | 760.00 | 1.00 | 0.00 | 0.27 | 0.00 | 0.57 | 0.02 | 1.00 |
| insight_global | 760.00 | 0.99 | 0.00 | 0.27 | 0.02 | 0.57 | 0.02 | 1.00 |
| predicate_relax | 566.00 | 0.89 | 0.09 | 0.23 | 0.10 | 0.48 | 0.12 | 1.00 |
| random | 760.00 | 1.00 | 0.00 | 0.83 | 0.00 | 0.83 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.35 | 0.48 |
| current | 0.06 | 0.08 | 0.86 |
| goal_recog | 0.19 | 0.26 | 0.55 |
| insight_generic | 0.00 | 0.44 | 0.56 |
| insight_global | 0.01 | 0.81 | 0.19 |
| predicate_relax | 0.04 | 0.13 | 0.83 |
| random | 0.00 | 0.07 | 0.93 |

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
    GP   NaN       161    0.497      0.761

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

