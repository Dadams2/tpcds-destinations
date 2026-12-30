# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=79 sessions; best trajectory goal_recog 0.30 vs best reference insight_global 0.06 (gap +0.24, p=2.21e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.10 |
| goal_recog | 0.48 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.19 |
| random | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.10 |
| goal_recog | 0.61 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.27 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.43 |
| goal_recog | 0.66 |
| insight_generic | 0.24 |
| insight_global | 0.26 |
| predicate_relax | 0.54 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.04 | 0.12 | 0.20 | 0.26 | 0.55 |
| ('GP', 'current') | 0.00 | 0.01 | 0.04 | 0.05 | 0.10 |
| ('GP', 'goal_recog') | 0.14 | 0.24 | 0.36 | 0.41 | 0.58 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.00 | 0.04 | 0.07 | 0.17 | 0.24 |
| ('GP', 'random') | 0.00 | 0.01 | 0.04 | 0.01 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 181.00 | 0.38 | 0.76 | 0.08 | 0.66 | 0.22 | 0.45 | 0.97 |
| current | 195.00 | 0.93 | 0.02 | 1.00 | 0.08 | 1.00 | 0.08 | 1.00 |
| goal_recog | 584.00 | 0.54 | 0.52 | 0.30 | 0.44 | 0.63 | 0.33 | 1.00 |
| insight_generic | 584.00 | 0.94 | 0.06 | 0.29 | 0.05 | 0.38 | 0.07 | 1.00 |
| insight_global | 584.00 | 0.93 | 0.06 | 0.29 | 0.06 | 0.38 | 0.09 | 1.00 |
| predicate_relax | 195.00 | 0.59 | 0.41 | 0.24 | 0.39 | 0.83 | 0.28 | 1.00 |
| random | 584.00 | 0.98 | 0.02 | 0.86 | 0.02 | 0.86 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.41 | 0.37 |
| current | 0.08 | 0.24 | 0.68 |
| goal_recog | 0.13 | 0.51 | 0.36 |
| insight_generic | 0.01 | 0.46 | 0.52 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.17 | 0.24 | 0.59 |
| random | 0.00 | 0.06 | 0.93 |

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
    GP   NaN       161    0.522      0.751

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

