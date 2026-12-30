# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=72 sessions; best trajectory attention_belief 0.40 vs best reference current 0.08 (gap +0.32, p=1.59e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.08 |
| goal_recog | 0.29 |
| insight_generic | 0.06 |
| insight_global | 0.07 |
| predicate_relax | 0.22 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.87 |
| current | 0.16 |
| goal_recog | 0.52 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.41 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.35 |
| goal_recog | 0.44 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.41 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.46 | 0.54 | 0.57 | 0.59 | 0.87 |
| ('GP', 'current') | 0.11 | 0.11 | 0.14 | 0.12 | 0.16 |
| ('GP', 'goal_recog') | 0.46 | 0.43 | 0.47 | 0.45 | 0.52 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.20 | 0.24 | 0.20 | 0.27 | 0.41 |
| ('GP', 'random') | 0.04 | 0.06 | 0.02 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 274.00 | 0.34 | 0.72 | 0.13 | 0.59 | 0.37 | 0.51 | 1.00 |
| current | 276.00 | 0.90 | 0.10 | 1.00 | 0.11 | 1.00 | 0.10 | 1.00 |
| goal_recog | 344.00 | 0.59 | 0.43 | 0.61 | 0.35 | 0.83 | 0.37 | 1.00 |
| insight_generic | 344.00 | 0.94 | 0.07 | 0.29 | 0.07 | 0.51 | 0.07 | 1.00 |
| insight_global | 344.00 | 0.94 | 0.07 | 0.29 | 0.07 | 0.51 | 0.09 | 1.00 |
| predicate_relax | 276.00 | 0.56 | 0.51 | 0.21 | 0.40 | 0.84 | 0.25 | 1.00 |
| random | 344.00 | 0.96 | 0.05 | 0.81 | 0.04 | 0.81 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.32 | 0.47 |
| current | 0.10 | 0.00 | 0.90 |
| goal_recog | 0.20 | 0.30 | 0.50 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.02 | 0.84 | 0.14 |
| predicate_relax | 0.18 | 0.06 | 0.77 |
| random | 0.01 | 0.04 | 0.95 |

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
    GP   NaN       161    0.615      0.587

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

