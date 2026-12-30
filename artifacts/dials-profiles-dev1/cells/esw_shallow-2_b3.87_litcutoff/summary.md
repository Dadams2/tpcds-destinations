# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=298 sessions; best trajectory goal_recog 0.63 vs best reference insight_global 0.08 (gap +0.54, p=2.34e-38); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.06 |
| goal_recog | 0.87 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.16 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.73 |
| current | 0.10 |
| goal_recog | 0.89 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.25 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.49 |
| goal_recog | 0.89 |
| insight_generic | 0.26 |
| insight_global | 0.28 |
| predicate_relax | 0.52 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.13 | 0.18 | 0.24 | 0.28 | 0.38 |
| ('GP', 'current') | 0.03 | 0.02 | 0.05 | 0.05 | 0.07 |
| ('GP', 'goal_recog') | 0.31 | 0.56 | 0.68 | 0.78 | 0.88 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.05 | 0.06 | 0.09 | 0.10 | 0.14 |
| ('GP', 'random') | 0.02 | 0.01 | 0.03 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5792.00 | 0.29 | 0.79 | 0.16 | 0.74 | 0.32 | 0.51 | 1.00 |
| current | 5991.00 | 0.92 | 0.07 | 1.00 | 0.09 | 1.00 | 0.08 | 1.00 |
| goal_recog | 13338.00 | 0.08 | 0.99 | 0.10 | 0.96 | 0.39 | 0.71 | 1.00 |
| insight_generic | 13338.00 | 0.96 | 0.03 | 0.29 | 0.07 | 0.50 | 0.05 | 1.00 |
| insight_global | 13338.00 | 0.94 | 0.03 | 0.29 | 0.09 | 0.50 | 0.07 | 1.00 |
| predicate_relax | 5991.00 | 0.77 | 0.24 | 0.22 | 0.23 | 0.46 | 0.19 | 1.00 |
| random | 13338.00 | 0.99 | 0.01 | 0.92 | 0.01 | 0.92 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.38 | 0.42 |
| current | 0.08 | 0.02 | 0.91 |
| goal_recog | 0.32 | 0.37 | 0.31 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.09 | 0.12 | 0.80 |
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
    GP   NaN       313    0.952      0.555

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

