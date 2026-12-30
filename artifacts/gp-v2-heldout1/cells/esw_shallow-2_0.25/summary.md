# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=8 sessions; best trajectory goal_recog 0.29 vs best reference random 0.01 (gap +0.27, p=0.0234); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.00 |
| goal_recog | 0.62 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.25 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.40 |
| goal_recog | 0.69 |
| insight_generic | 0.32 |
| insight_global | 0.42 |
| predicate_relax | 0.44 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.38 | 0.00 | 0.12 | 0.25 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.38 | 0.25 | 0.25 | 0.50 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.12 | 0.12 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 110.00 | 0.69 | 0.29 | 0.26 | 0.36 | 0.31 | 0.24 | 0.99 |
| current | 119.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.04 | 1.00 |
| goal_recog | 290.00 | 0.63 | 0.39 | 0.14 | 0.31 | 0.36 | 0.26 | 1.00 |
| insight_generic | 290.00 | 1.00 | 0.00 | 0.09 | 0.00 | 0.09 | 0.00 | 1.00 |
| insight_global | 290.00 | 1.00 | 0.00 | 0.09 | 0.00 | 0.09 | 0.00 | 1.00 |
| predicate_relax | 119.00 | 0.95 | 0.07 | 0.26 | 0.07 | 0.49 | 0.03 | 1.00 |
| random | 290.00 | 0.98 | 0.03 | 0.93 | 0.01 | 0.93 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.40 | 0.49 |
| current | 0.04 | 0.00 | 0.96 |
| goal_recog | 0.11 | 0.27 | 0.62 |
| insight_generic | 0.00 | 0.22 | 0.78 |
| insight_global | 0.00 | 0.50 | 0.50 |
| predicate_relax | 0.01 | 0.07 | 0.92 |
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
    GP   NaN       140    0.057      0.291

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

