# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=12 sessions; best trajectory goal_recog 0.25 vs best reference insight_generic 0.08 (gap +0.16, p=0.129); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.00 |
| goal_recog | 0.17 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.21 |
| goal_recog | 0.29 |
| insight_generic | 0.07 |
| insight_global | 0.07 |
| predicate_relax | 0.21 |
| random | 0.14 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.40 |
| goal_recog | 0.37 |
| insight_generic | 0.27 |
| insight_global | 0.25 |
| predicate_relax | 0.48 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.21 | 0.07 | 0.36 | 0.21 | 0.36 |
| ('GP', 'current') | 0.07 | 0.00 | 0.00 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.50 | 0.29 | 0.36 | 0.36 | 0.29 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.07 | 0.00 | 0.00 | 0.00 | 0.07 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.07 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 149.00 | 0.43 | 0.78 | 0.11 | 0.70 | 0.48 | 0.35 | 0.99 |
| current | 152.00 | 0.82 | 0.18 | 1.00 | 0.17 | 1.00 | 0.12 | 1.00 |
| goal_recog | 311.00 | 0.70 | 0.28 | 0.32 | 0.22 | 0.55 | 0.26 | 1.00 |
| insight_generic | 311.00 | 0.85 | 0.33 | 0.29 | 0.17 | 0.79 | 0.08 | 1.00 |
| insight_global | 311.00 | 0.85 | 0.33 | 0.29 | 0.17 | 0.79 | 0.08 | 1.00 |
| predicate_relax | 152.00 | 0.93 | 0.05 | 0.20 | 0.10 | 0.41 | 0.09 | 1.00 |
| random | 311.00 | 0.98 | 0.01 | 0.90 | 0.02 | 0.90 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.29 | 0.58 |
| current | 0.12 | 0.00 | 0.88 |
| goal_recog | 0.08 | 0.29 | 0.63 |
| insight_generic | 0.02 | 0.36 | 0.62 |
| insight_global | 0.02 | 0.87 | 0.12 |
| predicate_relax | 0.03 | 0.04 | 0.93 |
| random | 0.01 | 0.01 | 0.98 |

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
    GP   NaN        95    0.168      0.298

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

