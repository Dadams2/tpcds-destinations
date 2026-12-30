# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=72 sessions; best trajectory goal_recog 0.27 vs best reference insight_global 0.07 (gap +0.20, p=1.9e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.01 |
| goal_recog | 0.38 |
| insight_generic | 0.06 |
| insight_global | 0.07 |
| predicate_relax | 0.17 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.05 |
| goal_recog | 0.55 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.36 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.41 |
| goal_recog | 0.58 |
| insight_generic | 0.26 |
| insight_global | 0.27 |
| predicate_relax | 0.45 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.04 | 0.13 | 0.23 | 0.25 | 0.58 |
| ('GP', 'current') | 0.00 | 0.00 | 0.05 | 0.01 | 0.04 |
| ('GP', 'goal_recog') | 0.09 | 0.22 | 0.36 | 0.39 | 0.55 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.00 | 0.04 | 0.18 | 0.17 | 0.38 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.01 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 178.00 | 0.28 | 0.91 | 0.15 | 0.73 | 0.35 | 0.45 | 1.00 |
| current | 178.00 | 0.97 | 0.00 | 1.00 | 0.03 | 1.00 | 0.05 | 1.00 |
| goal_recog | 488.00 | 0.44 | 0.66 | 0.39 | 0.51 | 0.64 | 0.34 | 1.00 |
| insight_generic | 488.00 | 0.93 | 0.10 | 0.28 | 0.07 | 0.50 | 0.07 | 1.00 |
| insight_global | 488.00 | 0.91 | 0.10 | 0.28 | 0.12 | 0.50 | 0.10 | 1.00 |
| predicate_relax | 178.00 | 0.49 | 0.57 | 0.27 | 0.49 | 0.80 | 0.28 | 1.00 |
| random | 488.00 | 0.99 | 0.01 | 0.90 | 0.01 | 0.90 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.35 | 0.46 |
| current | 0.05 | 0.00 | 0.95 |
| goal_recog | 0.15 | 0.36 | 0.49 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.02 | 0.81 | 0.17 |
| predicate_relax | 0.19 | 0.04 | 0.77 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       161    0.478      0.731

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

