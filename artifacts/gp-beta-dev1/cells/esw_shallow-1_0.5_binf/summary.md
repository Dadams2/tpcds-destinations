# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=78 sessions; best trajectory goal_recog 0.85 vs best reference insight_global 0.06 (gap +0.79, p=5.73e-14); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.06 |
| goal_recog | 0.87 |
| insight_generic | 0.04 |
| insight_global | 0.06 |
| predicate_relax | 0.21 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.11 |
| goal_recog | 0.87 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.35 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.39 |
| goal_recog | 0.89 |
| insight_generic | 0.24 |
| insight_global | 0.27 |
| predicate_relax | 0.47 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.43 | 0.37 | 0.35 | 0.67 |
| ('GP', 'current') | 0.05 | 0.06 | 0.04 | 0.06 | 0.12 |
| ('GP', 'goal_recog') | 0.84 | 0.89 | 0.81 | 0.83 | 0.87 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.09 | 0.13 | 0.13 | 0.16 | 0.30 |
| ('GP', 'random') | 0.04 | 0.01 | 0.00 | 0.05 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 583.00 | 0.11 | 0.94 | 0.11 | 0.90 | 0.23 | 0.70 | 0.99 |
| current | 609.00 | 0.93 | 0.05 | 1.00 | 0.05 | 1.00 | 0.11 | 1.00 |
| goal_recog | 1249.00 | 0.05 | 0.99 | 0.11 | 0.98 | 0.46 | 0.89 | 1.00 |
| insight_generic | 1249.00 | 0.97 | 0.00 | 0.29 | 0.04 | 0.51 | 0.05 | 1.00 |
| insight_global | 1249.00 | 0.96 | 0.00 | 0.29 | 0.04 | 0.51 | 0.09 | 1.00 |
| predicate_relax | 609.00 | 0.51 | 0.55 | 0.23 | 0.52 | 0.56 | 0.34 | 1.00 |
| random | 1249.00 | 0.98 | 0.02 | 0.91 | 0.02 | 0.91 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.27 | 0.45 |
| current | 0.11 | 0.00 | 0.89 |
| goal_recog | 0.51 | 0.22 | 0.26 |
| insight_generic | 0.01 | 0.41 | 0.58 |
| insight_global | 0.02 | 0.77 | 0.21 |
| predicate_relax | 0.19 | 0.08 | 0.73 |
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
    GP   NaN       161    0.578       0.61

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

