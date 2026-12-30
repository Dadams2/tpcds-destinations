# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=49 sessions; best trajectory goal_recog 0.68 vs best reference current 0.10 (gap +0.57, p=6.43e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.08 |
| goal_recog | 0.69 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.22 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.81 |
| current | 0.09 |
| goal_recog | 0.72 |
| insight_generic | 0.02 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| current | 0.53 |
| goal_recog | 0.76 |
| insight_generic | 0.22 |
| insight_global | 0.26 |
| predicate_relax | 0.58 |
| random | 0.48 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.64 | 0.55 | 0.55 | 0.62 | 0.79 |
| ('GP', 'current') | 0.11 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.76 | 0.72 | 0.70 | 0.64 | 0.70 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.13 | 0.17 | 0.11 | 0.17 | 0.19 |
| ('GP', 'random') | 0.02 | 0.00 | 0.06 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 350.00 | 0.23 | 0.81 | 0.12 | 0.77 | 0.42 | 0.67 | 1.00 |
| current | 353.00 | 0.90 | 0.11 | 1.00 | 0.12 | 1.00 | 0.11 | 1.00 |
| goal_recog | 506.00 | 0.33 | 0.74 | 0.14 | 0.60 | 0.33 | 0.62 | 0.99 |
| insight_generic | 506.00 | 1.00 | 0.00 | 0.32 | 0.00 | 0.55 | 0.00 | 1.00 |
| insight_global | 506.00 | 0.97 | 0.00 | 0.32 | 0.07 | 0.55 | 0.04 | 1.00 |
| predicate_relax | 353.00 | 0.62 | 0.39 | 0.16 | 0.36 | 1.00 | 0.25 | 1.00 |
| random | 506.00 | 0.96 | 0.05 | 0.91 | 0.04 | 0.91 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.33 | 0.32 | 0.35 |
| current | 0.11 | 0.01 | 0.88 |
| goal_recog | 0.32 | 0.31 | 0.38 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.01 | 0.80 | 0.19 |
| predicate_relax | 0.19 | 0.05 | 0.77 |
| random | 0.01 | 0.04 | 0.95 |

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
    GP   NaN       161     0.41      0.646

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

