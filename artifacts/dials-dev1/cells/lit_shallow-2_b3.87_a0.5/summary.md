# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=62 sessions; best trajectory goal_recog 0.28 vs best reference insight_global 0.11 (gap +0.17, p=0.00213); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.03 |
| goal_recog | 0.47 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.08 |
| random | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.06 |
| goal_recog | 0.66 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.11 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.46 |
| goal_recog | 0.62 |
| insight_generic | 0.25 |
| insight_global | 0.30 |
| predicate_relax | 0.47 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.09 | 0.20 | 0.26 | 0.40 | 0.60 |
| ('GP', 'current') | 0.01 | 0.03 | 0.03 | 0.05 | 0.05 |
| ('GP', 'goal_recog') | 0.11 | 0.25 | 0.32 | 0.46 | 0.61 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.01 | 0.05 | 0.06 | 0.08 | 0.14 |
| ('GP', 'random') | 0.01 | 0.00 | 0.06 | 0.01 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 195.00 | 0.38 | 0.76 | 0.13 | 0.63 | 0.25 | 0.45 | 0.97 |
| current | 207.00 | 0.95 | 0.00 | 1.00 | 0.11 | 1.00 | 0.06 | 1.00 |
| goal_recog | 502.00 | 0.75 | 0.22 | 0.36 | 0.29 | 0.70 | 0.23 | 1.00 |
| insight_generic | 502.00 | 0.94 | 0.05 | 0.30 | 0.02 | 0.39 | 0.08 | 1.00 |
| insight_global | 502.00 | 0.93 | 0.05 | 0.30 | 0.02 | 0.39 | 0.12 | 1.00 |
| predicate_relax | 207.00 | 0.76 | 0.23 | 0.14 | 0.23 | 0.35 | 0.17 | 1.00 |
| random | 502.00 | 0.97 | 0.03 | 0.86 | 0.03 | 0.86 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.50 | 0.29 |
| current | 0.06 | 0.28 | 0.66 |
| goal_recog | 0.12 | 0.49 | 0.39 |
| insight_generic | 0.01 | 0.49 | 0.49 |
| insight_global | 0.02 | 0.82 | 0.16 |
| predicate_relax | 0.09 | 0.31 | 0.61 |
| random | 0.00 | 0.09 | 0.90 |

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
    GP   NaN       161    0.404      0.646

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

