# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=62 sessions; best trajectory goal_recog 0.25 vs best reference current 0.06 (gap +0.19, p=3.76e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.06 |
| goal_recog | 0.29 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.11 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.59 |
| current | 0.16 |
| goal_recog | 0.53 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.21 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.42 |
| goal_recog | 0.59 |
| insight_generic | 0.28 |
| insight_global | 0.37 |
| predicate_relax | 0.44 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.22 | 0.37 | 0.41 | 0.59 |
| ('GP', 'current') | 0.10 | 0.08 | 0.14 | 0.14 | 0.16 |
| ('GP', 'goal_recog') | 0.25 | 0.26 | 0.44 | 0.44 | 0.53 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.15 | 0.18 | 0.20 |
| ('GP', 'random') | 0.04 | 0.06 | 0.03 | 0.06 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 102.00 | 0.35 | 0.69 | 0.14 | 0.72 | 0.32 | 0.42 | 0.98 |
| current | 102.00 | 0.86 | 0.15 | 1.00 | 0.16 | 1.00 | 0.12 | 1.00 |
| goal_recog | 208.00 | 0.62 | 0.42 | 0.48 | 0.33 | 0.72 | 0.28 | 1.00 |
| insight_generic | 208.00 | 0.98 | 0.02 | 0.39 | 0.03 | 0.61 | 0.03 | 1.00 |
| insight_global | 208.00 | 0.98 | 0.02 | 0.39 | 0.03 | 0.61 | 0.03 | 1.00 |
| predicate_relax | 102.00 | 0.66 | 0.35 | 0.23 | 0.31 | 0.49 | 0.23 | 1.00 |
| random | 208.00 | 0.98 | 0.04 | 0.88 | 0.03 | 0.88 | 0.03 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.38 | 0.45 |
| current | 0.12 | 0.00 | 0.88 |
| goal_recog | 0.14 | 0.29 | 0.58 |
| insight_generic | 0.01 | 0.32 | 0.67 |
| insight_global | 0.01 | 0.66 | 0.34 |
| predicate_relax | 0.13 | 0.05 | 0.82 |
| random | 0.01 | 0.01 | 0.98 |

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
    GP   NaN       321    0.227        0.6

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

