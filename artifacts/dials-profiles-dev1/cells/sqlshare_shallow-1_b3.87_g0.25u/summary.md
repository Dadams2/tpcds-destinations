# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.66 vs best reference random 0.05 (gap +0.61, p=0.00391); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.00 |
| goal_recog | 0.55 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.00 |
| goal_recog | 0.58 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.45 |
| goal_recog | 0.57 |
| insight_generic | 0.17 |
| insight_global | 0.22 |
| predicate_relax | 0.47 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.92 | 0.83 | 0.58 | 0.58 | 0.67 |
| ('GP', 'current') | 0.08 | 0.08 | 0.00 | 0.08 | 0.00 |
| ('GP', 'goal_recog') | 1.00 | 0.83 | 0.58 | 0.58 | 0.58 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.00 | 0.08 | 0.00 |
| ('GP', 'random') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 32.00 | 0.43 | 0.62 | 0.35 | 0.50 | 0.45 | 0.62 | 0.99 |
| current | 32.00 | 0.91 | 0.00 | 1.00 | 0.00 | 1.00 | 0.19 | 1.00 |
| goal_recog | 47.00 | 0.81 | 0.17 | 0.40 | 0.17 | 0.75 | 0.40 | 0.98 |
| insight_generic | 47.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.40 | 0.00 | 0.85 |
| insight_global | 47.00 | 1.00 | 0.00 | 0.22 | 0.00 | 0.40 | 0.00 | 0.85 |
| predicate_relax | 32.00 | 0.90 | 0.00 | 0.46 | 0.06 | 1.00 | 0.22 | 1.00 |
| random | 47.00 | 0.88 | 0.17 | 0.83 | 0.08 | 0.83 | 0.09 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.26 | 0.49 | 0.26 |
| current | 0.19 | 0.00 | 0.81 |
| goal_recog | 0.14 | 0.35 | 0.51 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.00 | 0.68 | 0.32 |
| predicate_relax | 0.11 | 0.00 | 0.89 |
| random | 0.02 | 0.02 | 0.97 |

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
    GP   NaN       313    0.096      0.352

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

