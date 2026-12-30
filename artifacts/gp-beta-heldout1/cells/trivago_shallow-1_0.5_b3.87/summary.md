# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=13 sessions; best trajectory goal_recog 0.75 vs best reference current 0.08 (gap +0.67, p=0.000977); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| current | 0.08 |
| goal_recog | 0.85 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.00 |
| random | 0.08 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.88 |
| current | 0.06 |
| goal_recog | 0.75 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.00 |
| random | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| current | 0.49 |
| goal_recog | 0.72 |
| insight_generic | 0.31 |
| insight_global | 0.30 |
| predicate_relax | 0.48 |
| random | 0.57 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.75 | 0.81 | 0.75 | 0.75 | 0.81 |
| ('GP', 'current') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.81 | 0.81 | 0.62 | 0.69 | 0.69 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.06 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.06 | 0.00 | 0.12 | 0.06 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 36.00 | 0.12 | 0.89 | 0.42 | 0.89 | 0.53 | 0.69 | 1.00 |
| current | 63.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.06 | 1.00 |
| goal_recog | 63.00 | 0.81 | 0.06 | 0.41 | 0.06 | 0.60 | 0.40 | 0.99 |
| insight_generic | 63.00 | 0.89 | 0.19 | 0.32 | 0.16 | 1.00 | 0.08 | 1.00 |
| insight_global | 63.00 | 0.89 | 0.19 | 0.32 | 0.16 | 0.88 | 0.08 | 0.88 |
| predicate_relax | 63.00 | 0.92 | 0.06 | 0.84 | 0.12 | 0.84 | 0.08 | 1.00 |
| random | 63.00 | 0.96 | 0.06 | 0.58 | 0.06 | 0.58 | 0.03 | 0.95 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.42 | 0.31 | 0.28 |
| current | 0.06 | 0.06 | 0.87 |
| goal_recog | 0.18 | 0.56 | 0.25 |
| insight_generic | 0.02 | 0.46 | 0.52 |
| insight_global | 0.02 | 0.81 | 0.17 |
| predicate_relax | 0.02 | 0.14 | 0.84 |
| random | 0.01 | 0.06 | 0.93 |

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
    GP   NaN       294    0.119      0.206

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

