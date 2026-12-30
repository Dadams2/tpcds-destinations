# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=13 sessions; best trajectory goal_recog 0.34 vs best reference insight_generic 0.08 (gap +0.26, p=0.0537); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.15 |
| current | 0.00 |
| goal_recog | 0.46 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.08 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.00 |
| goal_recog | 0.62 |
| insight_generic | 0.08 |
| insight_global | 0.08 |
| predicate_relax | 0.23 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.50 |
| goal_recog | 0.64 |
| insight_generic | 0.22 |
| insight_global | 0.27 |
| predicate_relax | 0.50 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.23 | 0.23 | 0.23 | 0.15 |
| ('GP', 'current') | 0.00 | 0.08 | 0.15 | 0.08 | 0.00 |
| ('GP', 'goal_recog') | 0.08 | 0.46 | 0.46 | 0.39 | 0.31 |
| ('GP', 'insight_generic') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.08 | 0.00 | 0.15 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.08 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 220.00 | 0.54 | 0.55 | 0.11 | 0.46 | 0.40 | 0.23 | 0.99 |
| current | 221.00 | 0.94 | 0.09 | 1.00 | 0.04 | 1.00 | 0.07 | 1.00 |
| goal_recog | 516.00 | 0.51 | 0.57 | 0.30 | 0.39 | 0.54 | 0.32 | 1.00 |
| insight_generic | 516.00 | 1.00 | 0.00 | 0.29 | 0.00 | 0.70 | 0.03 | 0.91 |
| insight_global | 516.00 | 1.00 | 0.00 | 0.29 | 0.00 | 0.70 | 0.03 | 0.91 |
| predicate_relax | 221.00 | 0.96 | 0.04 | 0.22 | 0.06 | 0.43 | 0.06 | 1.00 |
| random | 516.00 | 0.98 | 0.02 | 0.93 | 0.02 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.45 | 0.41 |
| current | 0.07 | 0.00 | 0.93 |
| goal_recog | 0.15 | 0.27 | 0.58 |
| insight_generic | 0.01 | 0.37 | 0.63 |
| insight_global | 0.01 | 0.73 | 0.26 |
| predicate_relax | 0.03 | 0.10 | 0.87 |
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
    GP   NaN       161    0.081      0.306

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

