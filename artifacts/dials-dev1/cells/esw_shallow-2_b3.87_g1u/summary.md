# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=4 sessions; best trajectory goal_recog 0.05 vs best reference insight_generic 0.25 (gap -0.20, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.25 |
| insight_generic | 0.25 |
| insight_global | 0.25 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.25 |
| insight_generic | 0.25 |
| insight_global | 0.25 |
| predicate_relax | 0.00 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.17 |
| goal_recog | 0.45 |
| insight_generic | 0.30 |
| insight_global | 0.35 |
| predicate_relax | 0.17 |
| random | 0.10 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('GP', 'insight_generic') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'insight_global') | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 61.00 | 0.88 | 0.20 | 0.30 | 0.10 | 0.34 | 0.05 | 0.94 |
| current | 61.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 163.00 | 0.94 | 0.00 | 0.09 | 0.09 | 0.26 | 0.07 | 0.99 |
| insight_generic | 163.00 | 0.78 | 0.00 | 0.59 | 0.30 | 0.59 | 0.31 | 1.00 |
| insight_global | 163.00 | 0.78 | 0.00 | 0.59 | 0.30 | 0.59 | 0.31 | 1.00 |
| predicate_relax | 61.00 | 1.00 | 0.00 | 0.25 | 0.00 | 0.45 | 0.00 | 1.00 |
| random | 163.00 | 1.00 | 0.00 | 0.93 | 0.00 | 0.93 | 0.00 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.53 | 0.46 |
| current | 0.00 | 0.02 | 0.98 |
| goal_recog | 0.01 | 0.43 | 0.55 |
| insight_generic | 0.06 | 0.17 | 0.76 |
| insight_global | 0.06 | 0.68 | 0.26 |
| predicate_relax | 0.00 | 0.17 | 0.83 |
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
    GP   NaN       161    0.025      0.139

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

