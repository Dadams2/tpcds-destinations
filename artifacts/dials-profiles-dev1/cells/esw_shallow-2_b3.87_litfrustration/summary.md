# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.34 vs best reference insight_generic 0.09 (gap +0.25, p=0.125); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.18 |
| current | 0.00 |
| goal_recog | 0.55 |
| insight_generic | 0.09 |
| insight_global | 0.09 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.91 |
| current | 0.09 |
| goal_recog | 0.82 |
| insight_generic | 0.09 |
| insight_global | 0.09 |
| predicate_relax | 0.09 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.27 |
| goal_recog | 0.69 |
| insight_generic | 0.22 |
| insight_global | 0.27 |
| predicate_relax | 0.33 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.09 | 0.00 | 0.55 | 0.36 | 0.91 |
| ('GP', 'current') | 0.00 | 0.00 | 0.09 | 0.00 | 0.09 |
| ('GP', 'goal_recog') | 0.18 | 0.09 | 0.55 | 0.64 | 0.82 |
| ('GP', 'insight_generic') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.09 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 15.00 | 0.16 | 1.00 | 0.13 | 0.88 | 0.30 | 0.60 | 0.84 |
| current | 15.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.07 | 1.00 |
| goal_recog | 43.00 | 0.35 | 0.91 | 0.39 | 0.59 | 0.59 | 0.37 | 0.99 |
| insight_generic | 43.00 | 0.72 | 0.55 | 0.28 | 0.27 | 0.49 | 0.14 | 1.00 |
| insight_global | 43.00 | 0.72 | 0.55 | 0.28 | 0.27 | 0.49 | 0.14 | 1.00 |
| predicate_relax | 15.00 | 1.00 | 0.00 | 0.25 | 0.00 | 0.46 | 0.00 | 1.00 |
| random | 43.00 | 1.00 | 0.00 | 0.94 | 0.00 | 0.94 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.35 | 0.45 |
| current | 0.07 | 0.00 | 0.93 |
| goal_recog | 0.16 | 0.33 | 0.51 |
| insight_generic | 0.03 | 0.46 | 0.51 |
| insight_global | 0.03 | 0.82 | 0.15 |
| predicate_relax | 0.00 | 0.10 | 0.90 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       313    0.035       0.56

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

