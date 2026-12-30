# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=47 sessions; best trajectory goal_recog 0.18 vs best reference insight_global 0.06 (gap +0.12, p=0.0178); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.04 |
| goal_recog | 0.28 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.09 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.08 |
| goal_recog | 0.58 |
| insight_generic | 0.02 |
| insight_global | 0.06 |
| predicate_relax | 0.15 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.41 |
| goal_recog | 0.50 |
| insight_generic | 0.27 |
| insight_global | 0.29 |
| predicate_relax | 0.44 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.12 | 0.23 | 0.33 | 0.46 |
| ('GP', 'current') | 0.02 | 0.02 | 0.04 | 0.08 | 0.10 |
| ('GP', 'goal_recog') | 0.10 | 0.15 | 0.27 | 0.33 | 0.50 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.04 | 0.02 | 0.04 | 0.14 | 0.17 |
| ('GP', 'random') | 0.02 | 0.00 | 0.04 | 0.06 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 196.00 | 0.48 | 0.51 | 0.19 | 0.62 | 0.38 | 0.36 | 1.00 |
| current | 207.00 | 0.92 | 0.04 | 1.00 | 0.14 | 1.00 | 0.07 | 1.00 |
| goal_recog | 517.00 | 0.71 | 0.31 | 0.27 | 0.26 | 0.58 | 0.18 | 0.98 |
| insight_generic | 517.00 | 0.99 | 0.00 | 0.17 | 0.00 | 0.30 | 0.03 | 1.00 |
| insight_global | 517.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.30 | 0.06 | 1.00 |
| predicate_relax | 207.00 | 0.83 | 0.19 | 0.15 | 0.17 | 0.38 | 0.16 | 1.00 |
| random | 517.00 | 0.97 | 0.03 | 0.88 | 0.02 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.37 | 0.47 |
| current | 0.07 | 0.09 | 0.84 |
| goal_recog | 0.08 | 0.40 | 0.52 |
| insight_generic | 0.01 | 0.55 | 0.44 |
| insight_global | 0.01 | 0.84 | 0.14 |
| predicate_relax | 0.06 | 0.12 | 0.82 |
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
    GP   NaN       161    0.323      0.685

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

