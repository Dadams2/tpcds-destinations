# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=10 sessions; best trajectory goal_recog 0.33 vs best reference insight_generic 0.10 (gap +0.23, p=0.312); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.00 |
| goal_recog | 0.30 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.00 |
| goal_recog | 0.46 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.08 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.38 |
| goal_recog | 0.58 |
| insight_generic | 0.31 |
| insight_global | 0.31 |
| predicate_relax | 0.41 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.54 | 0.54 | 0.39 | 0.61 | 0.61 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.54 | 0.54 | 0.39 | 0.54 | 0.46 |
| ('GP', 'insight_generic') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.08 | 0.08 | 0.08 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 18.00 | 0.59 | 0.25 | 0.19 | 0.67 | 0.29 | 0.33 | 0.85 |
| current | 18.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 30.00 | 0.63 | 0.50 | 0.32 | 0.27 | 0.47 | 0.30 | 1.00 |
| insight_generic | 30.00 | 0.96 | 0.00 | 0.29 | 0.07 | 0.72 | 0.03 | 1.00 |
| insight_global | 30.00 | 0.96 | 0.00 | 0.29 | 0.07 | 0.72 | 0.03 | 1.00 |
| predicate_relax | 18.00 | 0.67 | 0.50 | 0.08 | 0.22 | 1.00 | 0.11 | 1.00 |
| random | 30.00 | 1.00 | 0.00 | 0.96 | 0.00 | 0.96 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.31 | 0.59 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.11 | 0.20 | 0.69 |
| insight_generic | 0.01 | 0.39 | 0.60 |
| insight_global | 0.01 | 0.75 | 0.24 |
| predicate_relax | 0.05 | 0.05 | 0.90 |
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
    GP   NaN       313    0.042      0.606

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

