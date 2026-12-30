# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory attention_belief 0.50 vs best reference insight_generic 0.50 (gap +0.00, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.50 |
| insight_global | 0.50 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.33 |
| goal_recog | 0.67 |
| insight_generic | 0.33 |
| insight_global | 0.33 |
| predicate_relax | 0.33 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.30 |
| goal_recog | 0.30 |
| insight_generic | 1.00 |
| insight_global | 1.00 |
| predicate_relax | 0.65 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.67 | 1.00 | 1.00 | 1.00 |
| ('GP', 'current') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'goal_recog') | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 |
| ('GP', 'insight_generic') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'insight_global') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'predicate_relax') | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2.00 | 0.25 | 1.00 | 0.04 | 1.00 | 0.04 | 0.50 | 0.51 |
| current | 2.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 2.00 | 0.75 | 0.00 | 0.61 | 0.00 | 0.61 | 0.50 | 0.90 |
| insight_generic | 2.00 | 0.75 | 0.00 | 0.16 | 0.00 | 0.16 | 0.50 | 0.16 |
| insight_global | 2.00 | 0.75 | 0.00 | 0.16 | 0.00 | 0.16 | 0.50 | 0.16 |
| predicate_relax | 2.00 | 1.00 | 0.00 | 0.03 | 0.00 | 0.03 | 0.00 | 0.93 |
| random | 2.00 | 1.00 | 0.00 | 0.70 | 0.00 | 0.70 | 0.00 | 0.88 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.40 | 0.30 | 0.30 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.40 | 0.30 | 0.30 |
| insight_generic | 0.10 | 0.90 | 0.00 |
| insight_global | 0.10 | 0.90 | 0.00 |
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
    GP   NaN        95    0.116      0.155

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

