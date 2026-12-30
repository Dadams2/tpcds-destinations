# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=125 sessions; best trajectory goal_recog 0.27 vs best reference insight_global 0.08 (gap +0.19, p=3.06e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.06 |
| goal_recog | 0.32 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.11 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.13 |
| goal_recog | 0.54 |
| insight_generic | 0.04 |
| insight_global | 0.09 |
| predicate_relax | 0.23 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.43 |
| goal_recog | 0.57 |
| insight_generic | 0.27 |
| insight_global | 0.36 |
| predicate_relax | 0.44 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.19 | 0.23 | 0.29 | 0.33 | 0.55 |
| ('GP', 'current') | 0.05 | 0.05 | 0.08 | 0.10 | 0.13 |
| ('GP', 'goal_recog') | 0.21 | 0.29 | 0.36 | 0.40 | 0.52 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.06 | 0.08 | 0.12 | 0.15 | 0.21 |
| ('GP', 'random') | 0.01 | 0.02 | 0.02 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 552.00 | 0.43 | 0.58 | 0.14 | 0.59 | 0.32 | 0.39 | 0.99 |
| current | 563.00 | 0.92 | 0.08 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 938.00 | 0.58 | 0.45 | 0.33 | 0.39 | 0.64 | 0.29 | 1.00 |
| insight_generic | 938.00 | 0.97 | 0.00 | 0.29 | 0.04 | 0.59 | 0.04 | 1.00 |
| insight_global | 938.00 | 0.91 | 0.08 | 0.29 | 0.08 | 0.59 | 0.09 | 1.00 |
| predicate_relax | 563.00 | 0.78 | 0.21 | 0.19 | 0.20 | 0.45 | 0.16 | 1.00 |
| random | 938.00 | 0.99 | 0.02 | 0.87 | 0.01 | 0.87 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.37 | 0.45 |
| current | 0.06 | 0.03 | 0.91 |
| goal_recog | 0.13 | 0.35 | 0.52 |
| insight_generic | 0.01 | 0.33 | 0.66 |
| insight_global | 0.02 | 0.67 | 0.31 |
| predicate_relax | 0.07 | 0.10 | 0.83 |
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
    GP   NaN       321    0.424      0.638

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

