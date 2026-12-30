# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=44 sessions; best trajectory goal_recog 0.28 vs best reference insight_generic 0.05 (gap +0.24, p=0.00182); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.02 |
| goal_recog | 0.36 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.05 |
| goal_recog | 0.54 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.32 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.38 |
| goal_recog | 0.55 |
| insight_generic | 0.23 |
| insight_global | 0.25 |
| predicate_relax | 0.42 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.22 | 0.27 | 0.37 | 0.39 | 0.53 |
| ('GP', 'current') | 0.02 | 0.02 | 0.05 | 0.03 | 0.05 |
| ('GP', 'goal_recog') | 0.24 | 0.29 | 0.47 | 0.47 | 0.54 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.02 | 0.05 | 0.15 | 0.22 | 0.32 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 64.00 | 0.17 | 1.00 | 0.07 | 0.84 | 0.39 | 0.55 | 0.98 |
| current | 64.00 | 0.97 | 0.00 | 1.00 | 0.00 | 1.00 | 0.05 | 1.00 |
| goal_recog | 142.00 | 0.60 | 0.50 | 0.42 | 0.44 | 0.61 | 0.34 | 1.00 |
| insight_generic | 142.00 | 0.98 | 0.00 | 0.19 | 0.00 | 0.37 | 0.05 | 1.00 |
| insight_global | 142.00 | 0.98 | 0.00 | 0.19 | 0.00 | 0.37 | 0.05 | 1.00 |
| predicate_relax | 64.00 | 0.38 | 0.75 | 0.30 | 0.66 | 1.00 | 0.34 | 1.00 |
| random | 142.00 | 0.99 | 0.00 | 0.89 | 0.01 | 0.89 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.25 | 0.26 | 0.49 |
| current | 0.05 | 0.00 | 0.95 |
| goal_recog | 0.19 | 0.34 | 0.47 |
| insight_generic | 0.01 | 0.52 | 0.47 |
| insight_global | 0.01 | 0.88 | 0.11 |
| predicate_relax | 0.25 | 0.06 | 0.69 |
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
    GP   NaN       161    0.366      0.715

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

