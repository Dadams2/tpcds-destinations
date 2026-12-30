# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=7 sessions; best trajectory goal_recog 0.25 vs best reference current 0.07 (gap +0.18, p=0.0312); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.14 |
| goal_recog | 0.57 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.14 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.00 |
| goal_recog | 0.71 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.14 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.36 |
| goal_recog | 0.47 |
| insight_generic | 0.21 |
| insight_global | 0.24 |
| predicate_relax | 0.49 |
| random | 0.39 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.43 | 0.14 | 0.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.14 | 0.14 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.43 | 0.43 | 0.29 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.14 | 0.14 | 0.14 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 123.00 | 0.66 | 0.52 | 0.32 | 0.29 | 0.54 | 0.15 | 0.97 |
| current | 123.00 | 0.99 | 0.00 | 1.00 | 0.00 | 1.00 | 0.02 | 1.00 |
| goal_recog | 265.00 | 0.63 | 0.41 | 0.24 | 0.27 | 0.48 | 0.22 | 1.00 |
| insight_generic | 265.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.29 | 0.00 | 0.78 |
| insight_global | 265.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.29 | 0.00 | 0.78 |
| predicate_relax | 123.00 | 0.97 | 0.03 | 0.28 | 0.03 | 0.46 | 0.03 | 1.00 |
| random | 265.00 | 1.00 | 0.00 | 0.93 | 0.00 | 0.93 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.05 | 0.29 | 0.67 |
| current | 0.02 | 0.00 | 0.98 |
| goal_recog | 0.05 | 0.21 | 0.74 |
| insight_generic | 0.00 | 0.56 | 0.44 |
| insight_global | 0.00 | 0.83 | 0.17 |
| predicate_relax | 0.01 | 0.05 | 0.94 |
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
    GP   NaN        95    0.074      0.271

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

