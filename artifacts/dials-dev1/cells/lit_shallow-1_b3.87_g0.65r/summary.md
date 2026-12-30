# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=42 sessions; best trajectory attention_belief 0.34 vs best reference insight_global 0.10 (gap +0.24, p=0.000942); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.02 |
| goal_recog | 0.14 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.07 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.07 |
| goal_recog | 0.11 |
| insight_generic | 0.04 |
| insight_global | 0.09 |
| predicate_relax | 0.13 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.33 |
| goal_recog | 0.33 |
| insight_generic | 0.25 |
| insight_global | 0.31 |
| predicate_relax | 0.35 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.52 | 0.41 | 0.30 | 0.30 | 0.33 |
| ('GP', 'current') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.28 | 0.28 | 0.17 | 0.15 | 0.11 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.04 | 0.04 | 0.04 | 0.09 | 0.11 |
| ('GP', 'random') | 0.02 | 0.02 | 0.02 | 0.02 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 302.00 | 0.67 | 0.35 | 0.20 | 0.25 | 0.42 | 0.29 | 1.00 |
| current | 321.00 | 0.95 | 0.03 | 1.00 | 0.08 | 1.00 | 0.06 | 1.00 |
| goal_recog | 416.00 | 0.80 | 0.22 | 0.21 | 0.19 | 0.52 | 0.18 | 1.00 |
| insight_generic | 416.00 | 0.96 | 0.00 | 0.30 | 0.09 | 0.60 | 0.05 | 1.00 |
| insight_global | 416.00 | 0.96 | 0.00 | 0.30 | 0.10 | 0.60 | 0.06 | 1.00 |
| predicate_relax | 321.00 | 0.91 | 0.09 | 0.20 | 0.06 | 0.40 | 0.08 | 1.00 |
| random | 416.00 | 0.98 | 0.01 | 0.79 | 0.02 | 0.79 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.48 | 0.43 |
| current | 0.06 | 0.03 | 0.90 |
| goal_recog | 0.06 | 0.38 | 0.56 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.01 | 0.75 | 0.24 |
| predicate_relax | 0.02 | 0.15 | 0.82 |
| random | 0.00 | 0.04 | 0.95 |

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
    GP   NaN       161    0.366       0.28

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

