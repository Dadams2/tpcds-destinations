# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=30 sessions; best trajectory goal_recog 0.16 vs best reference insight_global 0.10 (gap +0.06, p=0.432); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.10 |
| insight_generic | 0.07 |
| insight_global | 0.10 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.09 |
| current | 0.00 |
| goal_recog | 0.12 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.03 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.35 |
| goal_recog | 0.35 |
| insight_generic | 0.31 |
| insight_global | 0.33 |
| predicate_relax | 0.32 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.06 | 0.06 | 0.06 | 0.09 | 0.09 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.12 | 0.16 | 0.22 | 0.16 | 0.09 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.03 |
| ('GP', 'random') | 0.03 | 0.00 | 0.03 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 123.00 | 0.94 | 0.03 | 0.18 | 0.03 | 0.33 | 0.05 | 0.99 |
| current | 123.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 281.00 | 0.85 | 0.21 | 0.24 | 0.15 | 0.53 | 0.14 | 1.00 |
| insight_generic | 281.00 | 0.89 | 0.16 | 0.17 | 0.08 | 0.38 | 0.10 | 1.00 |
| insight_global | 281.00 | 0.89 | 0.16 | 0.17 | 0.08 | 0.38 | 0.11 | 1.00 |
| predicate_relax | 123.00 | 0.94 | 0.03 | 0.12 | 0.07 | 0.31 | 0.04 | 1.00 |
| random | 281.00 | 0.97 | 0.03 | 0.88 | 0.02 | 0.88 | 0.01 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.02 | 0.62 | 0.36 |
| current | 0.00 | 0.03 | 0.97 |
| goal_recog | 0.03 | 0.45 | 0.52 |
| insight_generic | 0.02 | 0.49 | 0.49 |
| insight_global | 0.02 | 0.85 | 0.12 |
| predicate_relax | 0.01 | 0.24 | 0.74 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       161    0.199      0.211

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

