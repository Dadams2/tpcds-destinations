# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory attention_belief 0.68 vs best reference random 0.03 (gap +0.65, p=0.000281); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.76 |
| current | 0.00 |
| goal_recog | 0.65 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.05 |
| goal_recog | 0.73 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.09 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.72 |
| current | 0.55 |
| goal_recog | 0.75 |
| insight_generic | 0.19 |
| insight_global | 0.21 |
| predicate_relax | 0.55 |
| random | 0.43 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.77 | 0.73 | 0.73 | 0.73 | 0.82 |
| ('GP', 'current') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.77 | 0.73 | 0.77 | 0.68 | 0.73 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.04 | 0.04 | 0.04 | 0.04 | 0.09 |
| ('GP', 'random') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 100.00 | 0.35 | 0.60 | 0.08 | 0.66 | 0.27 | 0.65 | 0.96 |
| current | 100.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 127.00 | 0.67 | 0.25 | 0.10 | 0.27 | 0.57 | 0.46 | 0.99 |
| insight_generic | 127.00 | 1.00 | 0.00 | 0.08 | 0.00 | 0.36 | 0.00 | 1.00 |
| insight_global | 127.00 | 1.00 | 0.00 | 0.08 | 0.00 | 0.36 | 0.00 | 1.00 |
| predicate_relax | 100.00 | 0.99 | 0.00 | 0.19 | 0.02 | 1.00 | 0.01 | 1.00 |
| random | 127.00 | 0.96 | 0.03 | 0.85 | 0.05 | 0.85 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.35 | 0.41 | 0.23 |
| current | 0.00 | 0.01 | 0.99 |
| goal_recog | 0.18 | 0.48 | 0.33 |
| insight_generic | 0.00 | 0.60 | 0.40 |
| insight_global | 0.00 | 0.92 | 0.08 |
| predicate_relax | 0.00 | 0.06 | 0.94 |
| random | 0.01 | 0.03 | 0.96 |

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
    GP   NaN       290    0.117      0.439

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

