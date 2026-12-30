# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory attention_belief 0.68 vs best reference insight_global 0.33 (gap +0.35, p=0.5); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.00 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.33 |
| predicate_relax | 0.00 |
| random | 0.33 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.00 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.33 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.63 |
| goal_recog | 0.83 |
| insight_generic | 0.33 |
| insight_global | 0.40 |
| predicate_relax | 0.60 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.67 | 0.67 | 1.00 | 1.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.33 | 0.67 | 0.67 | 0.67 | 1.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 17.00 | 0.00 | 1.00 | 0.13 | 1.00 | 0.14 | 0.94 | 0.49 |
| current | 17.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 29.00 | 0.38 | 0.43 | 0.34 | 0.57 | 0.57 | 0.52 | 0.73 |
| insight_generic | 29.00 | 1.00 | 0.00 | 0.27 | 0.00 | 0.27 | 0.00 | 0.81 |
| insight_global | 29.00 | 0.87 | 0.00 | 0.27 | 0.00 | 0.27 | 0.45 | 0.81 |
| predicate_relax | 17.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| random | 29.00 | 1.00 | 0.00 | 0.95 | 0.00 | 0.95 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.54 | 0.36 | 0.09 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.33 | 0.34 | 0.33 |
| insight_generic | 0.00 | 0.61 | 0.39 |
| insight_global | 0.18 | 0.79 | 0.03 |
| predicate_relax | 0.00 | 0.00 | 1.00 |
| random | 0.01 | 0.02 | 0.97 |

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
    GP   NaN       229    0.013      0.441

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

