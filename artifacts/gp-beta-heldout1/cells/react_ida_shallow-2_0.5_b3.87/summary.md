# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=19 sessions; best trajectory goal_recog 0.46 vs best reference insight_generic 0.11 (gap +0.36, p=0.000977); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.11 |
| goal_recog | 0.58 |
| insight_generic | 0.11 |
| insight_global | 0.11 |
| predicate_relax | 0.16 |
| random | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.24 |
| goal_recog | 0.67 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.29 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.43 |
| goal_recog | 0.69 |
| insight_generic | 0.30 |
| insight_global | 0.28 |
| predicate_relax | 0.36 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.29 | 0.29 | 0.33 | 0.43 | 0.71 |
| ('GP', 'current') | 0.10 | 0.10 | 0.14 | 0.14 | 0.29 |
| ('GP', 'goal_recog') | 0.43 | 0.48 | 0.48 | 0.57 | 0.67 |
| ('GP', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.10 | 0.05 | 0.14 | 0.14 | 0.29 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.05 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 61.00 | 0.11 | 0.93 | 0.03 | 0.90 | 0.20 | 0.74 | 0.87 |
| current | 61.00 | 0.60 | 0.53 | 1.00 | 0.43 | 1.00 | 0.25 | 1.00 |
| goal_recog | 152.00 | 0.24 | 0.95 | 0.08 | 0.75 | 0.45 | 0.49 | 0.99 |
| insight_generic | 152.00 | 0.90 | 0.00 | 0.19 | 0.05 | 0.58 | 0.18 | 1.00 |
| insight_global | 152.00 | 0.90 | 0.00 | 0.19 | 0.05 | 0.58 | 0.18 | 1.00 |
| predicate_relax | 61.00 | 0.73 | 0.20 | 0.21 | 0.27 | 0.38 | 0.26 | 1.00 |
| random | 152.00 | 0.94 | 0.05 | 0.97 | 0.04 | 0.97 | 0.05 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.32 | 0.46 |
| current | 0.25 | 0.00 | 0.75 |
| goal_recog | 0.22 | 0.24 | 0.54 |
| insight_generic | 0.04 | 0.43 | 0.53 |
| insight_global | 0.04 | 0.78 | 0.18 |
| predicate_relax | 0.09 | 0.20 | 0.71 |
| random | 0.01 | 0.02 | 0.97 |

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
    GP   NaN       294    0.071      0.869

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

