# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=15 sessions; best trajectory goal_recog 0.14 vs best reference insight_global 0.13 (gap +0.01, p=0.875); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.07 |
| current | 0.07 |
| goal_recog | 0.07 |
| insight_generic | 0.07 |
| insight_global | 0.13 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.06 |
| current | 0.06 |
| goal_recog | 0.06 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.06 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.43 |
| goal_recog | 0.46 |
| insight_generic | 0.24 |
| insight_global | 0.33 |
| predicate_relax | 0.40 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.12 | 0.06 | 0.12 | 0.06 | 0.06 |
| ('GP', 'current') | 0.00 | 0.00 | 0.12 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.12 | 0.12 | 0.19 | 0.06 | 0.06 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.12 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.06 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 47.00 | 0.82 | 0.25 | 0.27 | 0.25 | 0.32 | 0.13 | 0.89 |
| current | 47.00 | 0.97 | 0.00 | 1.00 | 0.00 | 1.00 | 0.06 | 1.00 |
| goal_recog | 121.00 | 0.91 | 0.03 | 0.21 | 0.13 | 0.39 | 0.13 | 1.00 |
| insight_generic | 121.00 | 0.99 | 0.00 | 0.29 | 0.02 | 0.48 | 0.01 | 1.00 |
| insight_global | 121.00 | 0.99 | 0.00 | 0.29 | 0.02 | 0.48 | 0.03 | 1.00 |
| predicate_relax | 47.00 | 0.89 | 0.17 | 0.13 | 0.12 | 0.34 | 0.09 | 1.00 |
| random | 121.00 | 0.99 | 0.00 | 0.87 | 0.02 | 0.87 | 0.01 | 0.96 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.08 | 0.54 | 0.38 |
| current | 0.06 | 0.00 | 0.94 |
| goal_recog | 0.05 | 0.35 | 0.60 |
| insight_generic | 0.00 | 0.42 | 0.57 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.03 | 0.39 | 0.58 |
| random | 0.00 | 0.03 | 0.96 |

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
    GP   NaN       321     0.05      0.219

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

