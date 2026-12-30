# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory goal_recog 0.30 vs best reference insight_generic 0.17 (gap +0.13, p=0.438); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.17 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.17 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.13 |
| current | 0.15 |
| goal_recog | 0.58 |
| insight_generic | 0.25 |
| insight_global | 0.25 |
| predicate_relax | 0.20 |
| random | 0.10 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.17 | 0.17 | 0.00 | 0.00 | 0.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.33 | 0.17 | 0.17 | 0.00 | 0.33 |
| ('GP', 'insight_generic') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'insight_global') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 72.00 | 0.77 | 0.39 | 0.28 | 0.22 | 0.44 | 0.12 | 0.96 |
| current | 73.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 183.00 | 0.88 | 0.22 | 0.09 | 0.17 | 0.30 | 0.19 | 0.99 |
| insight_generic | 183.00 | 0.78 | 0.00 | 0.59 | 0.38 | 0.59 | 0.27 | 1.00 |
| insight_global | 183.00 | 0.78 | 0.00 | 0.59 | 0.38 | 0.59 | 0.27 | 1.00 |
| predicate_relax | 73.00 | 1.00 | 0.00 | 0.26 | 0.00 | 0.46 | 0.00 | 1.00 |
| random | 183.00 | 0.99 | 0.02 | 0.91 | 0.01 | 0.91 | 0.01 | 0.97 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.03 | 0.53 | 0.45 |
| current | 0.00 | 0.01 | 0.99 |
| goal_recog | 0.04 | 0.42 | 0.54 |
| insight_generic | 0.06 | 0.18 | 0.77 |
| insight_global | 0.06 | 0.70 | 0.24 |
| predicate_relax | 0.00 | 0.18 | 0.82 |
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
    GP   NaN       161    0.099      0.183

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

