# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory goal_recog 0.42 vs best reference insight_global 0.50 (gap -0.08, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.50 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.29 |
| goal_recog | 0.86 |
| insight_generic | 0.14 |
| insight_global | 0.43 |
| predicate_relax | 0.29 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.30 |
| goal_recog | 0.30 |
| insight_generic | 0.20 |
| insight_global | 0.60 |
| predicate_relax | 0.30 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.86 | 0.86 | 0.71 | 0.86 | 1.00 |
| ('GP', 'current') | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |
| ('GP', 'goal_recog') | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 |
| ('GP', 'insight_generic') | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| ('GP', 'insight_global') | 0.43 | 0.43 | 0.43 | 0.43 | 0.43 |
| ('GP', 'predicate_relax') | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 3.00 | 0.72 | 0.00 | 0.07 | 0.50 | 0.35 | 0.33 | 0.86 |
| current | 3.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 5.00 | 0.75 | 0.00 | 0.85 | 0.00 | 0.90 | 0.40 | 0.97 |
| insight_generic | 5.00 | 1.00 | 0.00 | 0.53 | 0.00 | 0.53 | 0.00 | 0.81 |
| insight_global | 5.00 | 0.87 | 0.00 | 0.53 | 0.00 | 0.53 | 0.40 | 0.81 |
| predicate_relax | 3.00 | 1.00 | 0.00 | 0.02 | 0.00 | 0.06 | 0.00 | 0.11 |
| random | 5.00 | 1.00 | 0.00 | 0.68 | 0.00 | 0.68 | 0.00 | 0.86 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.47 | 0.27 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.20 | 0.32 | 0.48 |
| insight_generic | 0.00 | 0.52 | 0.48 |
| insight_global | 0.16 | 0.72 | 0.12 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
| random | 0.00 | 0.00 | 1.00 |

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
    GP   NaN       294    0.211      0.264

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

