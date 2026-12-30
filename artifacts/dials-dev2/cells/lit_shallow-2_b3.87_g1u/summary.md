# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=6 sessions; best trajectory goal_recog 0.17 vs best reference random 0.01 (gap +0.15, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.17 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.17 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.53 |
| goal_recog | 0.62 |
| insight_generic | 0.20 |
| insight_global | 0.35 |
| predicate_relax | 0.53 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.17 | 0.17 | 0.00 | 0.00 | 0.00 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.17 | 0.17 | 0.17 | 0.17 | 0.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.17 | 0.17 |
| ('GP', 'random') | 0.17 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 30.00 | 0.95 | 0.12 | 0.35 | 0.07 | 0.42 | 0.03 | 0.93 |
| current | 38.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 64.00 | 0.97 | 0.00 | 0.31 | 0.03 | 0.57 | 0.05 | 1.00 |
| insight_generic | 64.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.52 | 0.00 | 0.90 |
| insight_global | 64.00 | 1.00 | 0.00 | 0.17 | 0.00 | 0.52 | 0.00 | 0.90 |
| predicate_relax | 38.00 | 1.00 | 0.00 | 0.44 | 0.00 | 0.86 | 0.00 | 1.00 |
| random | 64.00 | 0.97 | 0.06 | 0.85 | 0.03 | 0.85 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.01 | 0.66 | 0.33 |
| current | 0.00 | 0.10 | 0.90 |
| goal_recog | 0.02 | 0.44 | 0.54 |
| insight_generic | 0.00 | 0.61 | 0.39 |
| insight_global | 0.00 | 0.80 | 0.20 |
| predicate_relax | 0.00 | 0.31 | 0.69 |
| random | 0.00 | 0.08 | 0.92 |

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
    GP   NaN       161    0.037      0.195

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

