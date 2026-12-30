# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory attention_belief 0.46 vs best reference current 0.16 (gap +0.30, p=0.0156); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.18 |
| goal_recog | 0.35 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.29 |
| random | 0.12 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.89 |
| current | 0.15 |
| goal_recog | 0.63 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.22 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.41 |
| goal_recog | 0.42 |
| insight_generic | 0.34 |
| insight_global | 0.34 |
| predicate_relax | 0.51 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.63 | 0.63 | 0.74 | 0.81 | 0.89 |
| ('GP', 'current') | 0.11 | 0.11 | 0.15 | 0.15 | 0.15 |
| ('GP', 'goal_recog') | 0.37 | 0.37 | 0.56 | 0.56 | 0.63 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.11 | 0.11 | 0.18 | 0.22 | 0.22 |
| ('GP', 'random') | 0.00 | 0.00 | 0.11 | 0.07 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 32.00 | 0.22 | 1.00 | 0.17 | 0.75 | 0.29 | 0.56 | 1.00 |
| current | 32.00 | 0.80 | 0.25 | 1.00 | 0.25 | 1.00 | 0.16 | 1.00 |
| goal_recog | 37.00 | 0.62 | 0.44 | 0.55 | 0.39 | 0.76 | 0.38 | 1.00 |
| insight_generic | 37.00 | 0.95 | 0.00 | 0.19 | 0.00 | 0.37 | 0.08 | 1.00 |
| insight_global | 37.00 | 0.90 | 0.00 | 0.19 | 0.11 | 0.37 | 0.14 | 1.00 |
| predicate_relax | 32.00 | 0.53 | 0.62 | 0.24 | 0.44 | 0.82 | 0.28 | 1.00 |
| random | 37.00 | 0.86 | 0.22 | 0.81 | 0.11 | 0.81 | 0.08 | 0.97 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.29 | 0.35 | 0.36 |
| current | 0.16 | 0.00 | 0.84 |
| goal_recog | 0.24 | 0.29 | 0.47 |
| insight_generic | 0.02 | 0.52 | 0.47 |
| insight_global | 0.03 | 0.78 | 0.20 |
| predicate_relax | 0.10 | 0.00 | 0.90 |
| random | 0.02 | 0.03 | 0.96 |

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
    GP   NaN       161     0.28      0.479

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

