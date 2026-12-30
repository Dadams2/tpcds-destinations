# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=77 sessions; best trajectory goal_recog 0.57 vs best reference insight_global 0.06 (gap +0.51, p=5.01e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.04 |
| goal_recog | 0.78 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.21 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.69 |
| current | 0.12 |
| goal_recog | 0.83 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.48 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.42 |
| goal_recog | 0.88 |
| insight_generic | 0.25 |
| insight_global | 0.28 |
| predicate_relax | 0.47 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.18 | 0.17 | 0.35 | 0.23 | 0.39 |
| ('GP', 'current') | 0.01 | 0.01 | 0.01 | 0.01 | 0.05 |
| ('GP', 'goal_recog') | 0.23 | 0.47 | 0.65 | 0.74 | 0.83 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.05 | 0.14 | 0.12 | 0.23 | 0.23 |
| ('GP', 'random') | 0.00 | 0.03 | 0.03 | 0.04 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 757.00 | 0.22 | 0.82 | 0.13 | 0.77 | 0.28 | 0.58 | 0.93 |
| current | 770.00 | 0.93 | 0.09 | 1.00 | 0.07 | 1.00 | 0.08 | 1.00 |
| goal_recog | 1826.00 | 0.12 | 0.97 | 0.07 | 0.93 | 0.25 | 0.65 | 1.00 |
| insight_generic | 1826.00 | 0.96 | 0.00 | 0.29 | 0.05 | 0.51 | 0.05 | 1.00 |
| insight_global | 1826.00 | 0.93 | 0.04 | 0.29 | 0.10 | 0.51 | 0.10 | 1.00 |
| predicate_relax | 770.00 | 0.54 | 0.49 | 0.21 | 0.49 | 0.48 | 0.31 | 1.00 |
| random | 1826.00 | 0.98 | 0.02 | 0.93 | 0.01 | 0.93 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.33 | 0.46 |
| current | 0.08 | 0.00 | 0.92 |
| goal_recog | 0.37 | 0.32 | 0.31 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.03 | 0.77 | 0.20 |
| predicate_relax | 0.17 | 0.13 | 0.71 |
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
    GP   NaN       161    0.478      0.564

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

