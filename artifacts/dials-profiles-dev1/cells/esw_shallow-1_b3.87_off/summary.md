# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=141 sessions; best trajectory goal_recog 0.65 vs best reference insight_global 0.09 (gap +0.57, p=1.88e-18); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.10 |
| goal_recog | 0.73 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.19 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.13 |
| goal_recog | 0.74 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.24 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.44 |
| goal_recog | 0.77 |
| insight_generic | 0.26 |
| insight_global | 0.27 |
| predicate_relax | 0.49 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.35 | 0.35 | 0.41 | 0.45 | 0.62 |
| ('GP', 'current') | 0.11 | 0.07 | 0.05 | 0.09 | 0.13 |
| ('GP', 'goal_recog') | 0.61 | 0.60 | 0.69 | 0.73 | 0.73 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.12 | 0.10 | 0.14 | 0.17 | 0.17 |
| ('GP', 'random') | 0.02 | 0.01 | 0.04 | 0.06 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1289.00 | 0.21 | 0.86 | 0.18 | 0.82 | 0.36 | 0.59 | 0.99 |
| current | 1355.00 | 0.93 | 0.07 | 1.00 | 0.08 | 1.00 | 0.09 | 1.00 |
| goal_recog | 2713.00 | 0.14 | 0.97 | 0.14 | 0.86 | 0.46 | 0.69 | 1.00 |
| insight_generic | 2713.00 | 0.97 | 0.00 | 0.28 | 0.04 | 0.48 | 0.05 | 1.00 |
| insight_global | 2713.00 | 0.96 | 0.00 | 0.28 | 0.04 | 0.48 | 0.07 | 1.00 |
| predicate_relax | 1355.00 | 0.76 | 0.25 | 0.22 | 0.22 | 0.51 | 0.19 | 1.00 |
| random | 2713.00 | 0.98 | 0.02 | 0.91 | 0.02 | 0.91 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.25 | 0.30 | 0.45 |
| current | 0.09 | 0.01 | 0.91 |
| goal_recog | 0.30 | 0.28 | 0.42 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.02 | 0.78 | 0.20 |
| predicate_relax | 0.10 | 0.09 | 0.81 |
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
    GP   NaN       313    0.537      0.584

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

