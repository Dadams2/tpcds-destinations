# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=10 sessions; best trajectory attention_belief 0.80 vs best reference current 0.45 (gap +0.35, p=0.125); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.70 |
| current | 0.40 |
| goal_recog | 0.40 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.40 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.43 |
| goal_recog | 0.29 |
| insight_generic | 0.07 |
| insight_global | 0.07 |
| predicate_relax | 0.29 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.48 |
| goal_recog | 0.40 |
| insight_generic | 0.21 |
| insight_global | 0.23 |
| predicate_relax | 0.39 |
| random | 0.51 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.93 | 0.93 | 0.86 | 0.93 | 1.00 |
| ('GP', 'current') | 0.43 | 0.43 | 0.36 | 0.36 | 0.43 |
| ('GP', 'goal_recog') | 0.43 | 0.43 | 0.29 | 0.29 | 0.29 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.36 | 0.29 | 0.43 | 0.43 | 0.29 |
| ('GP', 'random') | 0.07 | 0.00 | 0.07 | 0.07 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 18.00 | 0.06 | 1.00 | 0.20 | 1.00 | 0.53 | 0.89 | 0.92 |
| current | 20.00 | 0.22 | 1.00 | 1.00 | 0.80 | 1.00 | 0.50 | 1.00 |
| goal_recog | 20.00 | 0.36 | 0.60 | 0.47 | 0.70 | 0.58 | 0.60 | 1.00 |
| insight_generic | 20.00 | 0.93 | 0.00 | 0.12 | 0.10 | 0.27 | 0.05 | 1.00 |
| insight_global | 20.00 | 0.93 | 0.00 | 0.12 | 0.10 | 0.27 | 0.05 | 1.00 |
| predicate_relax | 20.00 | 0.55 | 0.40 | 0.51 | 0.40 | 0.55 | 0.50 | 1.00 |
| random | 20.00 | 0.95 | 0.00 | 0.78 | 0.10 | 0.78 | 0.05 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.51 | 0.19 | 0.30 |
| current | 0.50 | 0.00 | 0.50 |
| goal_recog | 0.32 | 0.18 | 0.50 |
| insight_generic | 0.01 | 0.54 | 0.45 |
| insight_global | 0.01 | 0.97 | 0.02 |
| predicate_relax | 0.15 | 0.00 | 0.85 |
| random | 0.01 | 0.05 | 0.94 |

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
    GP   NaN       229    0.109      0.395

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

