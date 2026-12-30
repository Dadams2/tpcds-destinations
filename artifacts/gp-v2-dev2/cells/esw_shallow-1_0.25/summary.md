# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=8 sessions; best trajectory goal_recog 0.35 vs best reference current 0.01 (gap +0.34, p=0.0625); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.00 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.10 |
| goal_recog | 0.40 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.10 |
| random | 0.20 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.36 |
| goal_recog | 0.41 |
| insight_generic | 0.14 |
| insight_global | 0.15 |
| predicate_relax | 0.39 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.20 | 0.50 | 0.10 | 0.40 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 |
| ('GP', 'goal_recog') | 0.50 | 0.30 | 0.50 | 0.50 | 0.40 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.20 | 0.00 | 0.00 | 0.10 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 88.00 | 0.66 | 0.32 | 0.26 | 0.39 | 0.43 | 0.20 | 0.92 |
| current | 92.00 | 0.93 | 0.13 | 1.00 | 0.07 | 1.00 | 0.03 | 1.00 |
| goal_recog | 178.00 | 0.81 | 0.27 | 0.09 | 0.16 | 0.33 | 0.23 | 1.00 |
| insight_generic | 178.00 | 1.00 | 0.00 | 0.08 | 0.00 | 0.29 | 0.00 | 1.00 |
| insight_global | 178.00 | 1.00 | 0.00 | 0.08 | 0.00 | 0.29 | 0.00 | 1.00 |
| predicate_relax | 92.00 | 0.93 | 0.09 | 0.34 | 0.07 | 0.52 | 0.07 | 1.00 |
| random | 178.00 | 0.99 | 0.02 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.06 | 0.46 | 0.48 |
| current | 0.03 | 0.00 | 0.97 |
| goal_recog | 0.07 | 0.41 | 0.52 |
| insight_generic | 0.00 | 0.50 | 0.50 |
| insight_global | 0.00 | 0.96 | 0.04 |
| predicate_relax | 0.02 | 0.08 | 0.91 |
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
    GP   NaN        95    0.126      0.286

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

