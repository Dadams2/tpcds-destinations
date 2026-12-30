# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=125 sessions; best trajectory goal_recog 0.27 vs best reference insight_global 0.09 (gap +0.18, p=1.19e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.06 |
| goal_recog | 0.36 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.11 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.13 |
| goal_recog | 0.59 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.20 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.42 |
| goal_recog | 0.59 |
| insight_generic | 0.26 |
| insight_global | 0.37 |
| predicate_relax | 0.43 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.15 | 0.19 | 0.31 | 0.30 | 0.60 |
| ('GP', 'current') | 0.05 | 0.05 | 0.08 | 0.10 | 0.13 |
| ('GP', 'goal_recog') | 0.19 | 0.24 | 0.38 | 0.42 | 0.58 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.05 | 0.07 | 0.11 | 0.12 | 0.19 |
| ('GP', 'random') | 0.02 | 0.03 | 0.02 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 413.00 | 0.45 | 0.59 | 0.16 | 0.61 | 0.34 | 0.42 | 0.99 |
| current | 414.00 | 0.94 | 0.06 | 1.00 | 0.05 | 1.00 | 0.07 | 1.00 |
| goal_recog | 824.00 | 0.51 | 0.60 | 0.37 | 0.44 | 0.75 | 0.30 | 1.00 |
| insight_generic | 824.00 | 0.96 | 0.00 | 0.31 | 0.07 | 0.60 | 0.06 | 1.00 |
| insight_global | 824.00 | 0.91 | 0.11 | 0.31 | 0.13 | 0.60 | 0.12 | 1.00 |
| predicate_relax | 414.00 | 0.78 | 0.21 | 0.19 | 0.21 | 0.44 | 0.16 | 1.00 |
| random | 824.00 | 0.99 | 0.01 | 0.86 | 0.01 | 0.86 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.40 | 0.42 |
| current | 0.07 | 0.02 | 0.91 |
| goal_recog | 0.14 | 0.37 | 0.49 |
| insight_generic | 0.01 | 0.31 | 0.68 |
| insight_global | 0.02 | 0.66 | 0.32 |
| predicate_relax | 0.07 | 0.08 | 0.85 |
| random | 0.00 | 0.02 | 0.97 |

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
    GP   NaN       321    0.424      0.626

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

