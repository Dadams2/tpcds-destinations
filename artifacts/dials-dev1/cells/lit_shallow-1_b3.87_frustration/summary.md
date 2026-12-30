# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=47 sessions; best trajectory attention_belief 0.38 vs best reference insight_global 0.13 (gap +0.25, p=0.00158); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.06 |
| goal_recog | 0.17 |
| insight_generic | 0.06 |
| insight_global | 0.13 |
| predicate_relax | 0.17 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.75 |
| current | 0.12 |
| goal_recog | 0.32 |
| insight_generic | 0.05 |
| insight_global | 0.11 |
| predicate_relax | 0.29 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.33 |
| goal_recog | 0.29 |
| insight_generic | 0.31 |
| insight_global | 0.34 |
| predicate_relax | 0.41 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.52 | 0.50 | 0.54 | 0.52 | 0.75 |
| ('GP', 'current') | 0.09 | 0.07 | 0.09 | 0.11 | 0.12 |
| ('GP', 'goal_recog') | 0.25 | 0.27 | 0.34 | 0.25 | 0.32 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.07 | 0.07 | 0.16 | 0.18 | 0.29 |
| ('GP', 'random') | 0.00 | 0.00 | 0.04 | 0.04 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 207.00 | 0.54 | 0.50 | 0.18 | 0.36 | 0.38 | 0.41 | 1.00 |
| current | 207.00 | 0.92 | 0.10 | 1.00 | 0.09 | 1.00 | 0.07 | 1.00 |
| goal_recog | 230.00 | 0.84 | 0.07 | 0.51 | 0.20 | 0.78 | 0.21 | 1.00 |
| insight_generic | 230.00 | 0.93 | 0.09 | 0.29 | 0.10 | 0.51 | 0.05 | 1.00 |
| insight_global | 230.00 | 0.91 | 0.09 | 0.29 | 0.12 | 0.51 | 0.11 | 1.00 |
| predicate_relax | 207.00 | 0.80 | 0.21 | 0.18 | 0.16 | 0.55 | 0.15 | 1.00 |
| random | 230.00 | 0.97 | 0.03 | 0.81 | 0.02 | 0.81 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.40 | 0.41 |
| current | 0.07 | 0.04 | 0.88 |
| goal_recog | 0.12 | 0.36 | 0.52 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.04 | 0.77 | 0.20 |
| predicate_relax | 0.06 | 0.06 | 0.88 |
| random | 0.00 | 0.07 | 0.93 |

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
    GP   NaN       161    0.429      0.513

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

