# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=9 sessions; best trajectory goal_recog 0.26 vs best reference random 0.01 (gap +0.26, p=0.125); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.11 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.20 |
| current | 0.10 |
| goal_recog | 0.20 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.10 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.27 |
| goal_recog | 0.31 |
| insight_generic | 0.20 |
| insight_global | 0.27 |
| predicate_relax | 0.27 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.30 | 0.50 | 0.20 | 0.20 |
| ('GP', 'current') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'goal_recog') | 0.30 | 0.30 | 0.50 | 0.30 | 0.20 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.20 | 0.20 | 0.10 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 60.00 | 0.80 | 0.13 | 0.09 | 0.20 | 0.31 | 0.35 | 0.80 |
| current | 60.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 101.00 | 0.75 | 0.20 | 0.32 | 0.24 | 0.46 | 0.32 | 0.93 |
| insight_generic | 101.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.68 | 0.00 | 1.00 |
| insight_global | 101.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.68 | 0.00 | 1.00 |
| predicate_relax | 60.00 | 0.88 | 0.13 | 1.00 | 0.07 | 1.00 | 0.03 | 1.00 |
| random | 101.00 | 0.99 | 0.00 | 0.94 | 0.02 | 0.94 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.25 | 0.47 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.24 | 0.22 | 0.54 |
| insight_generic | 0.00 | 0.37 | 0.63 |
| insight_global | 0.00 | 0.73 | 0.27 |
| predicate_relax | 0.05 | 0.14 | 0.81 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       290    0.034      0.373

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

