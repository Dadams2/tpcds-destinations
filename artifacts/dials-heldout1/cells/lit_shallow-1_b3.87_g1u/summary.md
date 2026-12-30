# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory goal_recog 0.18 vs best reference insight_global 0.06 (gap +0.12, p=0.0801); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.06 |
| current | 0.00 |
| goal_recog | 0.12 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.06 |
| current | 0.00 |
| goal_recog | 0.18 |
| insight_generic | 0.00 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.31 |
| goal_recog | 0.43 |
| insight_generic | 0.26 |
| insight_global | 0.31 |
| predicate_relax | 0.25 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.59 | 0.18 | 0.06 | 0.00 | 0.06 |
| ('GP', 'current') | 0.12 | 0.06 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.53 | 0.12 | 0.18 | 0.18 | 0.18 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.18 | 0.06 | 0.12 | 0.06 | 0.12 |
| ('GP', 'random') | 0.12 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 128.00 | 0.80 | 0.12 | 0.24 | 0.27 | 0.54 | 0.20 | 0.99 |
| current | 134.00 | 0.93 | 0.09 | 1.00 | 0.04 | 1.00 | 0.04 | 1.00 |
| goal_recog | 189.00 | 0.87 | 0.13 | 0.27 | 0.14 | 0.64 | 0.19 | 1.00 |
| insight_generic | 189.00 | 1.00 | 0.00 | 0.39 | 0.00 | 0.69 | 0.00 | 1.00 |
| insight_global | 189.00 | 1.00 | 0.00 | 0.39 | 0.00 | 0.69 | 0.03 | 1.00 |
| predicate_relax | 134.00 | 0.87 | 0.12 | 0.18 | 0.10 | 0.38 | 0.08 | 1.00 |
| random | 189.00 | 0.99 | 0.00 | 0.79 | 0.02 | 0.79 | 0.02 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.55 | 0.34 |
| current | 0.04 | 0.04 | 0.92 |
| goal_recog | 0.07 | 0.42 | 0.51 |
| insight_generic | 0.00 | 0.38 | 0.62 |
| insight_global | 0.01 | 0.74 | 0.26 |
| predicate_relax | 0.04 | 0.17 | 0.80 |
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
    GP   NaN       321    0.212       0.28

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

