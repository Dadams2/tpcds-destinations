# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=76 sessions; best trajectory attention_belief 0.36 vs best reference insight_global 0.09 (gap +0.26, p=8.85e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.09 |
| goal_recog | 0.17 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.17 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.66 |
| current | 0.09 |
| goal_recog | 0.30 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.22 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.33 |
| goal_recog | 0.34 |
| insight_generic | 0.27 |
| insight_global | 0.30 |
| predicate_relax | 0.42 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.45 | 0.48 | 0.47 | 0.44 | 0.64 |
| ('GP', 'current') | 0.07 | 0.08 | 0.06 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.26 | 0.27 | 0.33 | 0.28 | 0.30 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.08 | 0.09 | 0.15 | 0.17 | 0.22 |
| ('GP', 'random') | 0.02 | 0.00 | 0.04 | 0.04 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 434.00 | 0.49 | 0.59 | 0.20 | 0.47 | 0.39 | 0.40 | 1.00 |
| current | 452.00 | 0.94 | 0.06 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| goal_recog | 517.00 | 0.79 | 0.26 | 0.44 | 0.20 | 0.69 | 0.21 | 1.00 |
| insight_generic | 517.00 | 0.95 | 0.04 | 0.28 | 0.05 | 0.59 | 0.04 | 1.00 |
| insight_global | 517.00 | 0.94 | 0.05 | 0.28 | 0.07 | 0.59 | 0.06 | 1.00 |
| predicate_relax | 452.00 | 0.82 | 0.16 | 0.21 | 0.14 | 0.46 | 0.14 | 1.00 |
| random | 517.00 | 0.98 | 0.02 | 0.80 | 0.02 | 0.80 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.41 | 0.42 |
| current | 0.06 | 0.04 | 0.90 |
| goal_recog | 0.09 | 0.39 | 0.52 |
| insight_generic | 0.01 | 0.38 | 0.61 |
| insight_global | 0.01 | 0.81 | 0.18 |
| predicate_relax | 0.05 | 0.10 | 0.85 |
| random | 0.00 | 0.06 | 0.94 |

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
    GP   NaN       161    0.646      0.577

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

