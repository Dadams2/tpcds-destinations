# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=49 sessions; best trajectory attention_belief 0.46 vs best reference current 0.13 (gap +0.33, p=5.31e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.16 |
| goal_recog | 0.16 |
| insight_generic | 0.08 |
| insight_global | 0.10 |
| predicate_relax | 0.22 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.73 |
| current | 0.17 |
| goal_recog | 0.25 |
| insight_generic | 0.07 |
| insight_global | 0.08 |
| predicate_relax | 0.20 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.34 |
| goal_recog | 0.35 |
| insight_generic | 0.34 |
| insight_global | 0.34 |
| predicate_relax | 0.43 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.68 | 0.58 | 0.46 | 0.53 | 0.61 |
| ('GP', 'current') | 0.10 | 0.10 | 0.12 | 0.12 | 0.15 |
| ('GP', 'goal_recog') | 0.32 | 0.25 | 0.27 | 0.22 | 0.27 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.09 | 0.12 | 0.17 | 0.19 | 0.20 |
| ('GP', 'random') | 0.02 | 0.02 | 0.05 | 0.05 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 492.00 | 0.32 | 0.80 | 0.13 | 0.66 | 0.35 | 0.49 | 1.00 |
| current | 505.00 | 0.77 | 0.36 | 1.00 | 0.21 | 1.00 | 0.18 | 1.00 |
| goal_recog | 609.00 | 0.86 | 0.12 | 0.31 | 0.10 | 0.68 | 0.15 | 1.00 |
| insight_generic | 609.00 | 0.97 | 0.03 | 0.27 | 0.04 | 0.48 | 0.03 | 1.00 |
| insight_global | 609.00 | 0.96 | 0.05 | 0.27 | 0.05 | 0.48 | 0.04 | 1.00 |
| predicate_relax | 505.00 | 0.74 | 0.24 | 0.21 | 0.20 | 0.43 | 0.23 | 1.00 |
| random | 609.00 | 0.95 | 0.07 | 0.77 | 0.04 | 0.77 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.35 | 0.41 |
| current | 0.18 | 0.04 | 0.78 |
| goal_recog | 0.07 | 0.35 | 0.59 |
| insight_generic | 0.01 | 0.40 | 0.59 |
| insight_global | 0.01 | 0.81 | 0.18 |
| predicate_relax | 0.09 | 0.07 | 0.84 |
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
    GP   NaN       161    0.478      0.525

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

