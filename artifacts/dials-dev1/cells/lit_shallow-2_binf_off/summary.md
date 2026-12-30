# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=67 sessions; best trajectory goal_recog 0.25 vs best reference insight_global 0.06 (gap +0.19, p=6.04e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.01 |
| goal_recog | 0.34 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.15 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.07 |
| goal_recog | 0.53 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.42 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.39 |
| goal_recog | 0.57 |
| insight_generic | 0.24 |
| insight_global | 0.27 |
| predicate_relax | 0.44 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.04 | 0.17 | 0.21 | 0.25 | 0.53 |
| ('GP', 'current') | 0.00 | 0.01 | 0.04 | 0.01 | 0.06 |
| ('GP', 'goal_recog') | 0.08 | 0.22 | 0.35 | 0.38 | 0.53 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.00 | 0.08 | 0.14 | 0.19 | 0.40 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 243.00 | 0.26 | 0.84 | 0.13 | 0.75 | 0.34 | 0.44 | 1.00 |
| current | 244.00 | 0.95 | 0.00 | 1.00 | 0.03 | 1.00 | 0.09 | 1.00 |
| goal_recog | 592.00 | 0.46 | 0.66 | 0.26 | 0.49 | 0.59 | 0.32 | 1.00 |
| insight_generic | 592.00 | 0.95 | 0.08 | 0.30 | 0.04 | 0.38 | 0.03 | 1.00 |
| insight_global | 592.00 | 0.94 | 0.08 | 0.30 | 0.08 | 0.38 | 0.08 | 1.00 |
| predicate_relax | 244.00 | 0.56 | 0.51 | 0.17 | 0.40 | 0.40 | 0.31 | 1.00 |
| random | 592.00 | 0.98 | 0.02 | 0.88 | 0.01 | 0.88 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.25 | 0.55 |
| current | 0.09 | 0.00 | 0.91 |
| goal_recog | 0.14 | 0.38 | 0.48 |
| insight_generic | 0.01 | 0.47 | 0.52 |
| insight_global | 0.02 | 0.80 | 0.18 |
| predicate_relax | 0.17 | 0.07 | 0.76 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       161    0.447      0.742

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

