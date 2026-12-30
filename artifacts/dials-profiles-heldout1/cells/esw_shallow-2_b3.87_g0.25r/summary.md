# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=84 sessions; best trajectory goal_recog 0.16 vs best reference insight_global 0.10 (gap +0.06, p=0.0493); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.00 |
| current | 0.00 |
| goal_recog | 0.14 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.02 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.08 |
| current | 0.01 |
| goal_recog | 0.15 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.02 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.30 |
| goal_recog | 0.42 |
| insight_generic | 0.20 |
| insight_global | 0.30 |
| predicate_relax | 0.30 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.06 | 0.06 | 0.01 | 0.00 | 0.05 |
| ('GP', 'current') | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.19 | 0.18 | 0.11 | 0.13 | 0.15 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.02 | 0.02 | 0.02 | 0.01 | 0.04 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 846.00 | 0.91 | 0.09 | 0.17 | 0.11 | 0.33 | 0.06 | 0.99 |
| current | 872.00 | 0.96 | 0.06 | 1.00 | 0.03 | 1.00 | 0.01 | 1.00 |
| goal_recog | 2318.00 | 0.91 | 0.08 | 0.13 | 0.09 | 0.38 | 0.12 | 1.00 |
| insight_generic | 2318.00 | 0.92 | 0.05 | 0.18 | 0.10 | 0.36 | 0.09 | 1.00 |
| insight_global | 2318.00 | 0.86 | 0.12 | 0.18 | 0.18 | 0.36 | 0.13 | 1.00 |
| predicate_relax | 872.00 | 0.97 | 0.03 | 0.23 | 0.03 | 0.51 | 0.03 | 1.00 |
| random | 2318.00 | 1.00 | 0.00 | 0.93 | 0.00 | 0.93 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.02 | 0.55 | 0.43 |
| current | 0.01 | 0.02 | 0.97 |
| goal_recog | 0.04 | 0.44 | 0.52 |
| insight_generic | 0.02 | 0.43 | 0.56 |
| insight_global | 0.03 | 0.90 | 0.07 |
| predicate_relax | 0.01 | 0.15 | 0.84 |
| random | 0.00 | 0.02 | 0.98 |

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
    GP   NaN       290     0.29      0.191

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

