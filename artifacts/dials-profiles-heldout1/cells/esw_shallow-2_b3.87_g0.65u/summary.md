# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=33 sessions; best trajectory goal_recog 0.07 vs best reference insight_global 0.06 (gap +0.01, p=0.311); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.12 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.12 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.03 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.23 |
| goal_recog | 0.41 |
| insight_generic | 0.16 |
| insight_global | 0.26 |
| predicate_relax | 0.24 |
| random | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.03 | 0.00 | 0.00 | 0.03 | 0.03 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.15 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.03 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 411.00 | 0.98 | 0.02 | 0.13 | 0.02 | 0.32 | 0.02 | 0.96 |
| current | 420.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 1144.00 | 0.96 | 0.02 | 0.15 | 0.05 | 0.35 | 0.05 | 1.00 |
| insight_generic | 1144.00 | 0.96 | 0.00 | 0.36 | 0.09 | 0.45 | 0.04 | 1.00 |
| insight_global | 1144.00 | 0.92 | 0.09 | 0.36 | 0.14 | 0.45 | 0.07 | 1.00 |
| predicate_relax | 420.00 | 0.99 | 0.01 | 0.26 | 0.02 | 0.52 | 0.01 | 1.00 |
| random | 1144.00 | 1.00 | 0.00 | 0.93 | 0.00 | 0.93 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.57 | 0.42 |
| current | 0.00 | 0.04 | 0.95 |
| goal_recog | 0.01 | 0.43 | 0.56 |
| insight_generic | 0.01 | 0.37 | 0.62 |
| insight_global | 0.01 | 0.92 | 0.06 |
| predicate_relax | 0.00 | 0.17 | 0.83 |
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
    GP   NaN       290    0.114      0.143

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

