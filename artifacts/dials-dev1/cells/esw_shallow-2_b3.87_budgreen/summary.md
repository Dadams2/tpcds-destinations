# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory goal_recog 0.45 vs best reference insight_global 0.14 (gap +0.31, p=0.188); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.14 |
| goal_recog | 0.57 |
| insight_generic | 0.00 |
| insight_global | 0.14 |
| predicate_relax | 0.14 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| current | 0.14 |
| goal_recog | 0.71 |
| insight_generic | 0.00 |
| insight_global | 0.14 |
| predicate_relax | 0.14 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.31 |
| goal_recog | 0.64 |
| insight_generic | 0.10 |
| insight_global | 0.29 |
| predicate_relax | 0.39 |
| random | 0.39 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.29 | 0.14 | 0.86 | 0.43 | 0.86 |
| ('GP', 'current') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'goal_recog') | 0.43 | 0.29 | 0.71 | 0.71 | 0.71 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'predicate_relax') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 17.00 | 0.16 | 1.00 | 0.07 | 1.00 | 0.15 | 0.53 | 0.88 |
| current | 17.00 | 0.80 | 0.00 | 1.00 | 0.25 | 1.00 | 0.23 | 1.00 |
| goal_recog | 27.00 | 0.32 | 0.86 | 0.16 | 0.57 | 0.42 | 0.48 | 0.97 |
| insight_generic | 27.00 | 1.00 | 0.00 | 0.50 | 0.00 | 0.82 | 0.00 | 1.00 |
| insight_global | 27.00 | 0.46 | 0.86 | 0.50 | 0.43 | 0.82 | 0.22 | 1.00 |
| predicate_relax | 17.00 | 0.67 | 0.50 | 0.11 | 0.25 | 0.27 | 0.29 | 1.00 |
| random | 27.00 | 1.00 | 0.00 | 0.94 | 0.00 | 0.94 | 0.00 | 0.94 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.15 | 0.61 |
| current | 0.23 | 0.00 | 0.77 |
| goal_recog | 0.22 | 0.11 | 0.67 |
| insight_generic | 0.00 | 0.30 | 0.70 |
| insight_global | 0.04 | 0.85 | 0.10 |
| predicate_relax | 0.08 | 0.05 | 0.87 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       161    0.043      0.561

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

