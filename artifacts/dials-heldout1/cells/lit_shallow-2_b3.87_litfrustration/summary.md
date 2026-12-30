# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=58 sessions; best trajectory goal_recog 0.24 vs best reference current 0.07 (gap +0.18, p=0.000287); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.07 |
| goal_recog | 0.28 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.10 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.17 |
| goal_recog | 0.52 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.19 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.41 |
| goal_recog | 0.58 |
| insight_generic | 0.29 |
| insight_global | 0.37 |
| predicate_relax | 0.42 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.22 | 0.22 | 0.39 | 0.42 | 0.59 |
| ('GP', 'current') | 0.10 | 0.09 | 0.14 | 0.14 | 0.17 |
| ('GP', 'goal_recog') | 0.25 | 0.28 | 0.43 | 0.42 | 0.52 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.10 | 0.09 | 0.14 | 0.16 | 0.19 |
| ('GP', 'random') | 0.04 | 0.06 | 0.03 | 0.06 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 83.00 | 0.29 | 0.76 | 0.14 | 0.81 | 0.31 | 0.46 | 0.99 |
| current | 83.00 | 0.82 | 0.19 | 1.00 | 0.19 | 1.00 | 0.14 | 1.00 |
| goal_recog | 181.00 | 0.64 | 0.38 | 0.50 | 0.31 | 0.68 | 0.27 | 1.00 |
| insight_generic | 181.00 | 0.97 | 0.02 | 0.41 | 0.03 | 0.63 | 0.04 | 1.00 |
| insight_global | 181.00 | 0.97 | 0.02 | 0.41 | 0.03 | 0.63 | 0.04 | 1.00 |
| predicate_relax | 83.00 | 0.73 | 0.29 | 0.31 | 0.26 | 1.00 | 0.20 | 1.00 |
| random | 181.00 | 0.97 | 0.04 | 0.90 | 0.03 | 0.90 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.36 | 0.46 |
| current | 0.14 | 0.00 | 0.85 |
| goal_recog | 0.14 | 0.23 | 0.63 |
| insight_generic | 0.01 | 0.35 | 0.64 |
| insight_global | 0.01 | 0.69 | 0.30 |
| predicate_relax | 0.12 | 0.04 | 0.84 |
| random | 0.01 | 0.01 | 0.98 |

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
    GP   NaN       321    0.215      0.607

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

