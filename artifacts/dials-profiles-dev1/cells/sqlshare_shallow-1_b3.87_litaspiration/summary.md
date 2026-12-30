# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=100 sessions; best trajectory goal_recog 0.71 vs best reference insight_global 0.12 (gap +0.59, p=1.63e-12); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.07 |
| goal_recog | 0.73 |
| insight_generic | 0.07 |
| insight_global | 0.12 |
| predicate_relax | 0.22 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.79 |
| current | 0.08 |
| goal_recog | 0.75 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.19 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| current | 0.54 |
| goal_recog | 0.73 |
| insight_generic | 0.24 |
| insight_global | 0.30 |
| predicate_relax | 0.60 |
| random | 0.46 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.71 | 0.61 | 0.58 | 0.58 | 0.77 |
| ('GP', 'current') | 0.09 | 0.08 | 0.07 | 0.07 | 0.08 |
| ('GP', 'goal_recog') | 0.77 | 0.74 | 0.71 | 0.69 | 0.73 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.12 | 0.15 | 0.13 | 0.15 | 0.20 |
| ('GP', 'random') | 0.03 | 0.03 | 0.05 | 0.06 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 649.00 | 0.19 | 0.82 | 0.19 | 0.82 | 0.48 | 0.69 | 1.00 |
| current | 652.00 | 0.92 | 0.07 | 1.00 | 0.10 | 1.00 | 0.08 | 1.00 |
| goal_recog | 1016.00 | 0.34 | 0.74 | 0.14 | 0.59 | 0.38 | 0.63 | 1.00 |
| insight_generic | 1016.00 | 0.96 | 0.06 | 0.27 | 0.05 | 0.48 | 0.03 | 1.00 |
| insight_global | 1016.00 | 0.94 | 0.06 | 0.27 | 0.09 | 0.48 | 0.09 | 1.00 |
| predicate_relax | 652.00 | 0.62 | 0.45 | 0.17 | 0.36 | 1.00 | 0.23 | 1.00 |
| random | 1016.00 | 0.96 | 0.04 | 0.91 | 0.04 | 0.91 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.36 | 0.27 | 0.37 |
| current | 0.08 | 0.02 | 0.90 |
| goal_recog | 0.32 | 0.27 | 0.41 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.20 | 0.06 | 0.74 |
| random | 0.01 | 0.04 | 0.96 |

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
    GP   NaN       313    0.415      0.649

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

