# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory goal_recog 0.94 vs best reference current 0.33 (gap +0.60, p=0.125); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.33 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.33 |
| random | 0.17 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.25 |
| goal_recog | 0.88 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.25 |
| random | 0.25 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.53 |
| goal_recog | 0.77 |
| insight_generic | 0.38 |
| insight_global | 0.42 |
| predicate_relax | 0.53 |
| random | 0.43 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 1.00 | 0.88 | 0.75 | 0.88 | 1.00 |
| ('GP', 'current') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'goal_recog') | 0.88 | 0.75 | 0.88 | 0.88 | 0.88 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'random') | 0.25 | 0.12 | 0.25 | 0.25 | 0.25 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 13.00 | 0.04 | 1.00 | 0.06 | 1.00 | 0.10 | 0.92 | 0.61 |
| current | 18.00 | 0.65 | 0.50 | 1.00 | 0.44 | 1.00 | 0.22 | 1.00 |
| goal_recog | 18.00 | 0.18 | 1.00 | 0.02 | 0.67 | 0.75 | 0.83 | 0.97 |
| insight_generic | 18.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.40 | 0.00 | 0.93 |
| insight_global | 18.00 | 1.00 | 0.00 | 0.12 | 0.00 | 0.40 | 0.00 | 0.93 |
| predicate_relax | 18.00 | 0.90 | 0.00 | 0.88 | 0.00 | 1.00 | 0.22 | 1.00 |
| random | 18.00 | 0.88 | 0.00 | 0.60 | 0.22 | 0.60 | 0.11 | 0.96 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.66 | 0.25 | 0.09 |
| current | 0.22 | 0.00 | 0.78 |
| goal_recog | 0.47 | 0.36 | 0.18 |
| insight_generic | 0.00 | 0.51 | 0.49 |
| insight_global | 0.00 | 0.82 | 0.18 |
| predicate_relax | 0.09 | 0.04 | 0.86 |
| random | 0.02 | 0.00 | 0.98 |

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
    GP   NaN       161    0.106      0.195

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

