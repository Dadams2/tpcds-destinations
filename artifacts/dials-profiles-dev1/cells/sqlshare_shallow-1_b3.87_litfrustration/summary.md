# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=28 sessions; best trajectory goal_recog 0.87 vs best reference insight_global 0.18 (gap +0.69, p=8.85e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.11 |
| goal_recog | 0.86 |
| insight_generic | 0.14 |
| insight_global | 0.18 |
| predicate_relax | 0.14 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.94 |
| current | 0.08 |
| goal_recog | 0.92 |
| insight_generic | 0.11 |
| insight_global | 0.17 |
| predicate_relax | 0.11 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.55 |
| goal_recog | 0.72 |
| insight_generic | 0.27 |
| insight_global | 0.32 |
| predicate_relax | 0.58 |
| random | 0.45 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.92 | 0.92 | 0.89 | 0.86 | 0.94 |
| ('GP', 'current') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.92 | 0.92 | 0.89 | 0.89 | 0.92 |
| ('GP', 'insight_generic') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'insight_global') | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.11 | 0.11 | 0.11 |
| ('GP', 'random') | 0.06 | 0.06 | 0.06 | 0.11 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 49.00 | 0.07 | 0.92 | 0.19 | 0.88 | 0.38 | 0.86 | 0.90 |
| current | 49.00 | 0.71 | 0.33 | 1.00 | 0.17 | 1.00 | 0.10 | 1.00 |
| goal_recog | 52.00 | 0.30 | 0.54 | 0.63 | 0.69 | 0.83 | 0.85 | 1.00 |
| insight_generic | 52.00 | 0.95 | 0.00 | 0.28 | 0.08 | 0.38 | 0.10 | 1.00 |
| insight_global | 52.00 | 0.94 | 0.00 | 0.28 | 0.08 | 0.38 | 0.14 | 1.00 |
| predicate_relax | 49.00 | 0.78 | 0.42 | 1.00 | 0.25 | 1.00 | 0.14 | 1.00 |
| random | 52.00 | 0.94 | 0.08 | 0.86 | 0.04 | 0.86 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.42 | 0.18 | 0.40 |
| current | 0.10 | 0.00 | 0.90 |
| goal_recog | 0.43 | 0.18 | 0.39 |
| insight_generic | 0.02 | 0.39 | 0.59 |
| insight_global | 0.03 | 0.82 | 0.15 |
| predicate_relax | 0.09 | 0.03 | 0.88 |
| random | 0.01 | 0.04 | 0.96 |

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
    GP   NaN       313    0.185      0.551

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

