# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=24 sessions; best trajectory goal_recog 0.66 vs best reference current 0.14 (gap +0.52, p=0.000476); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.12 |
| goal_recog | 0.67 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.21 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.93 |
| current | 0.17 |
| goal_recog | 0.70 |
| insight_generic | 0.00 |
| insight_global | 0.03 |
| predicate_relax | 0.27 |
| random | 0.10 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.47 |
| goal_recog | 0.65 |
| insight_generic | 0.15 |
| insight_global | 0.15 |
| predicate_relax | 0.53 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.63 | 0.63 | 0.80 | 0.87 | 0.93 |
| ('GP', 'current') | 0.13 | 0.13 | 0.10 | 0.13 | 0.17 |
| ('GP', 'goal_recog') | 0.73 | 0.73 | 0.70 | 0.70 | 0.70 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.13 | 0.13 | 0.20 | 0.23 | 0.27 |
| ('GP', 'random') | 0.03 | 0.03 | 0.10 | 0.10 | 0.10 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 28.00 | 0.06 | 1.00 | 0.19 | 0.93 | 0.41 | 0.75 | 0.92 |
| current | 30.00 | 0.83 | 0.25 | 1.00 | 0.13 | 1.00 | 0.13 | 1.00 |
| goal_recog | 40.00 | 0.53 | 0.30 | 0.67 | 0.40 | 0.88 | 0.65 | 1.00 |
| insight_generic | 40.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.49 | 0.00 | 1.00 |
| insight_global | 40.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.49 | 0.00 | 1.00 |
| predicate_relax | 30.00 | 0.83 | 0.12 | 0.65 | 0.27 | 1.00 | 0.20 | 1.00 |
| random | 40.00 | 1.00 | 0.00 | 0.90 | 0.00 | 0.90 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.23 | 0.50 |
| current | 0.13 | 0.00 | 0.87 |
| goal_recog | 0.26 | 0.21 | 0.53 |
| insight_generic | 0.00 | 0.48 | 0.52 |
| insight_global | 0.00 | 0.77 | 0.23 |
| predicate_relax | 0.10 | 0.00 | 0.90 |
| random | 0.01 | 0.03 | 0.97 |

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
    GP   NaN       313    0.163       0.54

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

