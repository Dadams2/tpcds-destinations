# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=86 sessions; best trajectory attention_belief 0.36 vs best reference insight_global 0.12 (gap +0.24, p=4.22e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.07 |
| goal_recog | 0.24 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.15 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.12 |
| goal_recog | 0.23 |
| insight_generic | 0.06 |
| insight_global | 0.12 |
| predicate_relax | 0.16 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.35 |
| goal_recog | 0.39 |
| insight_generic | 0.29 |
| insight_global | 0.38 |
| predicate_relax | 0.39 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.47 | 0.38 | 0.35 | 0.35 | 0.42 |
| ('GP', 'current') | 0.07 | 0.07 | 0.07 | 0.10 | 0.12 |
| ('GP', 'goal_recog') | 0.34 | 0.27 | 0.21 | 0.21 | 0.23 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.13 | 0.14 | 0.17 | 0.17 | 0.17 |
| ('GP', 'random') | 0.05 | 0.04 | 0.01 | 0.04 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 494.00 | 0.68 | 0.32 | 0.21 | 0.33 | 0.43 | 0.29 | 1.00 |
| current | 519.00 | 0.94 | 0.06 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 646.00 | 0.80 | 0.22 | 0.27 | 0.16 | 0.65 | 0.17 | 1.00 |
| insight_generic | 646.00 | 0.93 | 0.14 | 0.48 | 0.07 | 0.59 | 0.05 | 1.00 |
| insight_global | 646.00 | 0.92 | 0.14 | 0.48 | 0.07 | 0.59 | 0.08 | 1.00 |
| predicate_relax | 519.00 | 0.85 | 0.15 | 0.21 | 0.10 | 0.47 | 0.09 | 1.00 |
| random | 646.00 | 0.98 | 0.02 | 0.79 | 0.03 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.49 | 0.34 |
| current | 0.06 | 0.04 | 0.90 |
| goal_recog | 0.09 | 0.42 | 0.49 |
| insight_generic | 0.01 | 0.32 | 0.67 |
| insight_global | 0.02 | 0.69 | 0.30 |
| predicate_relax | 0.05 | 0.15 | 0.80 |
| random | 0.00 | 0.06 | 0.94 |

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
    GP   NaN       321    0.427      0.342

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

