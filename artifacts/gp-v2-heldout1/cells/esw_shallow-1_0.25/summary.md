# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory goal_recog 0.29 vs best reference random 0.04 (gap +0.25, p=0.00781); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.06 |
| goal_recog | 0.41 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.89 |
| current | 0.17 |
| goal_recog | 0.44 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.22 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.49 |
| goal_recog | 0.51 |
| insight_generic | 0.23 |
| insight_global | 0.34 |
| predicate_relax | 0.56 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.39 | 0.06 | 0.17 | 0.50 | 0.50 |
| ('GP', 'current') | 0.11 | 0.00 | 0.00 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.33 | 0.22 | 0.22 | 0.33 | 0.39 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.06 | 0.00 | 0.00 | 0.11 | 0.11 |
| ('GP', 'random') | 0.00 | 0.00 | 0.06 | 0.06 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 150.00 | 0.47 | 0.40 | 0.27 | 0.63 | 0.37 | 0.53 | 0.98 |
| current | 152.00 | 0.81 | 0.21 | 1.00 | 0.10 | 1.00 | 0.07 | 1.00 |
| goal_recog | 391.00 | 0.39 | 0.83 | 0.21 | 0.56 | 0.54 | 0.34 | 1.00 |
| insight_generic | 391.00 | 1.00 | 0.00 | 0.09 | 0.00 | 0.30 | 0.00 | 1.00 |
| insight_global | 391.00 | 1.00 | 0.00 | 0.09 | 0.00 | 0.30 | 0.00 | 1.00 |
| predicate_relax | 152.00 | 0.91 | 0.10 | 0.20 | 0.10 | 0.48 | 0.10 | 1.00 |
| random | 391.00 | 0.95 | 0.05 | 0.92 | 0.04 | 0.92 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.41 | 0.38 |
| current | 0.07 | 0.00 | 0.93 |
| goal_recog | 0.10 | 0.30 | 0.60 |
| insight_generic | 0.00 | 0.25 | 0.75 |
| insight_global | 0.00 | 0.74 | 0.26 |
| predicate_relax | 0.03 | 0.04 | 0.93 |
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
    GP   NaN       140    0.157      0.323

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

