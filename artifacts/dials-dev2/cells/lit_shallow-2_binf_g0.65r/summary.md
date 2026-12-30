# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=59 sessions; best trajectory goal_recog 0.24 vs best reference insight_global 0.08 (gap +0.15, p=0.0298); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.12 |
| current | 0.03 |
| goal_recog | 0.19 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.07 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| current | 0.05 |
| goal_recog | 0.19 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.19 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.33 |
| goal_recog | 0.42 |
| insight_generic | 0.27 |
| insight_global | 0.29 |
| predicate_relax | 0.34 |
| random | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.20 | 0.14 | 0.12 | 0.14 |
| ('GP', 'current') | 0.03 | 0.03 | 0.05 | 0.06 | 0.05 |
| ('GP', 'goal_recog') | 0.38 | 0.28 | 0.23 | 0.19 | 0.19 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.03 | 0.03 | 0.12 | 0.14 | 0.17 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.02 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 218.00 | 0.76 | 0.22 | 0.12 | 0.18 | 0.36 | 0.16 | 0.98 |
| current | 220.00 | 0.98 | 0.04 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 451.00 | 0.87 | 0.15 | 0.33 | 0.14 | 0.58 | 0.17 | 1.00 |
| insight_generic | 451.00 | 0.92 | 0.09 | 0.30 | 0.10 | 0.52 | 0.10 | 1.00 |
| insight_global | 451.00 | 0.88 | 0.09 | 0.30 | 0.15 | 0.52 | 0.14 | 1.00 |
| predicate_relax | 220.00 | 0.91 | 0.09 | 0.25 | 0.07 | 0.51 | 0.05 | 1.00 |
| random | 451.00 | 0.99 | 0.01 | 0.85 | 0.00 | 0.85 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.52 | 0.41 |
| current | 0.01 | 0.01 | 0.98 |
| goal_recog | 0.06 | 0.44 | 0.50 |
| insight_generic | 0.02 | 0.44 | 0.54 |
| insight_global | 0.03 | 0.82 | 0.15 |
| predicate_relax | 0.03 | 0.20 | 0.77 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       161    0.398        0.3

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

