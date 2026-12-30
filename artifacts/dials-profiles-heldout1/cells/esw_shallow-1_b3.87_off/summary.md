# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=147 sessions; best trajectory goal_recog 0.60 vs best reference insight_global 0.08 (gap +0.52, p=9.31e-19); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.06 |
| goal_recog | 0.67 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.11 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.79 |
| current | 0.12 |
| goal_recog | 0.71 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.20 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.46 |
| goal_recog | 0.76 |
| insight_generic | 0.22 |
| insight_global | 0.29 |
| predicate_relax | 0.47 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.35 | 0.33 | 0.35 | 0.37 | 0.61 |
| ('GP', 'current') | 0.09 | 0.06 | 0.04 | 0.06 | 0.10 |
| ('GP', 'goal_recog') | 0.56 | 0.56 | 0.63 | 0.64 | 0.70 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.12 | 0.12 | 0.16 |
| ('GP', 'random') | 0.01 | 0.03 | 0.02 | 0.01 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1295.00 | 0.23 | 0.83 | 0.15 | 0.82 | 0.37 | 0.55 | 0.99 |
| current | 1331.00 | 0.86 | 0.19 | 1.00 | 0.13 | 1.00 | 0.10 | 1.00 |
| goal_recog | 2698.00 | 0.20 | 0.88 | 0.17 | 0.80 | 0.54 | 0.63 | 1.00 |
| insight_generic | 2698.00 | 0.93 | 0.06 | 0.18 | 0.11 | 0.45 | 0.07 | 1.00 |
| insight_global | 2698.00 | 0.92 | 0.06 | 0.18 | 0.13 | 0.45 | 0.08 | 1.00 |
| predicate_relax | 1331.00 | 0.81 | 0.16 | 0.22 | 0.20 | 0.47 | 0.18 | 1.00 |
| random | 2698.00 | 0.99 | 0.01 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.34 | 0.44 |
| current | 0.10 | 0.01 | 0.90 |
| goal_recog | 0.29 | 0.27 | 0.44 |
| insight_generic | 0.01 | 0.40 | 0.59 |
| insight_global | 0.02 | 0.93 | 0.06 |
| predicate_relax | 0.08 | 0.10 | 0.82 |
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
    GP   NaN       290    0.597      0.582

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

