# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=86 sessions; best trajectory goal_recog 0.40 vs best reference insight_global 0.12 (gap +0.28, p=6.76e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.06 |
| goal_recog | 0.49 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.23 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.06 |
| goal_recog | 0.63 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.18 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.47 |
| goal_recog | 0.65 |
| insight_generic | 0.26 |
| insight_global | 0.30 |
| predicate_relax | 0.56 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.24 | 0.27 | 0.36 | 0.44 | 0.56 |
| ('GP', 'current') | 0.03 | 0.06 | 0.04 | 0.05 | 0.06 |
| ('GP', 'goal_recog') | 0.35 | 0.36 | 0.47 | 0.53 | 0.63 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.03 | 0.09 | 0.09 | 0.19 | 0.16 |
| ('GP', 'random') | 0.00 | 0.03 | 0.01 | 0.01 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 214.00 | 0.39 | 0.74 | 0.11 | 0.58 | 0.32 | 0.42 | 0.99 |
| current | 216.00 | 0.89 | 0.15 | 1.00 | 0.10 | 1.00 | 0.13 | 1.00 |
| goal_recog | 473.00 | 0.58 | 0.42 | 0.34 | 0.43 | 0.65 | 0.41 | 1.00 |
| insight_generic | 473.00 | 0.94 | 0.05 | 0.31 | 0.07 | 0.54 | 0.06 | 1.00 |
| insight_global | 473.00 | 0.91 | 0.07 | 0.31 | 0.13 | 0.54 | 0.14 | 1.00 |
| predicate_relax | 216.00 | 0.63 | 0.39 | 0.30 | 0.41 | 0.88 | 0.34 | 1.00 |
| random | 473.00 | 0.99 | 0.01 | 0.78 | 0.01 | 0.78 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.56 | 0.26 |
| current | 0.13 | 0.38 | 0.49 |
| goal_recog | 0.17 | 0.63 | 0.20 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.04 | 0.79 | 0.17 |
| predicate_relax | 0.15 | 0.37 | 0.47 |
| random | 0.00 | 0.16 | 0.84 |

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
    GP   NaN       161    0.627      0.742

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

