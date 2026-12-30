# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory goal_recog 0.33 vs best reference insight_global 0.17 (gap +0.16, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.17 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.75 |
| goal_recog | 0.82 |
| insight_generic | 0.15 |
| insight_global | 0.33 |
| predicate_relax | 0.75 |
| random | 0.62 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.17 | 0.17 | 0.50 | 0.33 | 0.33 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.17 | 0.17 | 0.50 | 0.50 | 0.50 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'predicate_relax') | 0.17 | 0.17 | 0.17 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 25.00 | 0.58 | 0.50 | 0.32 | 0.50 | 0.38 | 0.28 | 0.97 |
| current | 39.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 49.00 | 0.76 | 0.50 | 0.35 | 0.25 | 0.56 | 0.18 | 0.96 |
| insight_generic | 49.00 | 1.00 | 0.00 | 0.54 | 0.00 | 0.64 | 0.00 | 1.00 |
| insight_global | 49.00 | 0.97 | 0.08 | 0.54 | 0.04 | 0.64 | 0.02 | 0.89 |
| predicate_relax | 39.00 | 0.62 | 0.20 | 0.75 | 0.50 | 0.75 | 0.28 | 1.00 |
| random | 49.00 | 1.00 | 0.00 | 0.66 | 0.00 | 0.66 | 0.00 | 0.97 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.06 | 0.50 | 0.44 |
| current | 0.00 | 0.05 | 0.95 |
| goal_recog | 0.06 | 0.50 | 0.44 |
| insight_generic | 0.00 | 0.43 | 0.57 |
| insight_global | 0.00 | 0.87 | 0.13 |
| predicate_relax | 0.08 | 0.15 | 0.77 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       294     0.02      0.194

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

