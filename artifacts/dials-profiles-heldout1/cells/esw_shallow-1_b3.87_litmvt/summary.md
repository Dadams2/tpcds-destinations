# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=19 sessions; best trajectory goal_recog 0.68 vs best reference current 0.12 (gap +0.56, p=0.000488); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.11 |
| goal_recog | 0.63 |
| insight_generic | 0.05 |
| insight_global | 0.11 |
| predicate_relax | 0.16 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.16 |
| goal_recog | 0.72 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.32 |
| random | 0.12 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.46 |
| goal_recog | 0.62 |
| insight_generic | 0.24 |
| insight_global | 0.29 |
| predicate_relax | 0.51 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.56 | 0.56 | 0.76 | 0.76 | 1.00 |
| ('GP', 'current') | 0.12 | 0.12 | 0.16 | 0.12 | 0.16 |
| ('GP', 'goal_recog') | 0.80 | 0.80 | 0.76 | 0.72 | 0.72 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.16 | 0.16 | 0.32 | 0.28 | 0.32 |
| ('GP', 'random') | 0.00 | 0.00 | 0.04 | 0.04 | 0.12 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 20.00 | 0.13 | 1.00 | 0.17 | 0.80 | 0.29 | 0.70 | 0.75 |
| current | 20.00 | 0.91 | 0.20 | 1.00 | 0.10 | 1.00 | 0.15 | 1.00 |
| goal_recog | 39.00 | 0.76 | 0.00 | 0.61 | 0.30 | 0.72 | 0.51 | 1.00 |
| insight_generic | 39.00 | 0.90 | 0.10 | 0.28 | 0.15 | 0.35 | 0.08 | 1.00 |
| insight_global | 39.00 | 0.89 | 0.10 | 0.28 | 0.15 | 0.35 | 0.10 | 1.00 |
| predicate_relax | 20.00 | 0.67 | 0.40 | 0.30 | 0.20 | 1.00 | 0.25 | 1.00 |
| random | 39.00 | 1.00 | 0.00 | 0.91 | 0.00 | 0.91 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.38 | 0.36 | 0.26 |
| current | 0.15 | 0.00 | 0.85 |
| goal_recog | 0.22 | 0.24 | 0.54 |
| insight_generic | 0.01 | 0.42 | 0.56 |
| insight_global | 0.02 | 0.88 | 0.10 |
| predicate_relax | 0.23 | 0.13 | 0.64 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       290    0.155      0.482

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

