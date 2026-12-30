# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=64 sessions; best trajectory attention_belief 0.35 vs best reference current 0.09 (gap +0.26, p=7.57e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.09 |
| goal_recog | 0.33 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.22 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.17 |
| goal_recog | 0.56 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.45 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.32 |
| goal_recog | 0.46 |
| insight_generic | 0.27 |
| insight_global | 0.27 |
| predicate_relax | 0.39 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.37 | 0.48 | 0.59 | 0.56 | 0.83 |
| ('GP', 'current') | 0.09 | 0.15 | 0.16 | 0.13 | 0.17 |
| ('GP', 'goal_recog') | 0.35 | 0.36 | 0.49 | 0.41 | 0.56 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.21 | 0.24 | 0.23 | 0.27 | 0.45 |
| ('GP', 'random') | 0.01 | 0.07 | 0.04 | 0.05 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 245.00 | 0.38 | 0.67 | 0.16 | 0.61 | 0.39 | 0.47 | 1.00 |
| current | 247.00 | 0.87 | 0.16 | 1.00 | 0.14 | 1.00 | 0.10 | 1.00 |
| goal_recog | 306.00 | 0.57 | 0.35 | 0.58 | 0.41 | 0.86 | 0.33 | 1.00 |
| insight_generic | 306.00 | 0.91 | 0.09 | 0.37 | 0.11 | 0.60 | 0.08 | 1.00 |
| insight_global | 306.00 | 0.91 | 0.09 | 0.37 | 0.11 | 0.60 | 0.11 | 1.00 |
| predicate_relax | 247.00 | 0.57 | 0.45 | 0.24 | 0.39 | 0.89 | 0.25 | 1.00 |
| random | 306.00 | 0.95 | 0.07 | 0.80 | 0.05 | 0.80 | 0.04 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.32 | 0.49 |
| current | 0.10 | 0.00 | 0.89 |
| goal_recog | 0.18 | 0.30 | 0.52 |
| insight_generic | 0.02 | 0.43 | 0.56 |
| insight_global | 0.02 | 0.84 | 0.14 |
| predicate_relax | 0.18 | 0.06 | 0.75 |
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
    GP   NaN       161    0.602      0.597

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

