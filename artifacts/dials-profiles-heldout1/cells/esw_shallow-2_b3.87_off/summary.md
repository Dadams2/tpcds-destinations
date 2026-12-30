# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=135 sessions; best trajectory goal_recog 0.46 vs best reference insight_global 0.10 (gap +0.35, p=2.49e-13); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.05 |
| goal_recog | 0.75 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.10 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.70 |
| current | 0.07 |
| goal_recog | 0.80 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.21 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.45 |
| goal_recog | 0.84 |
| insight_generic | 0.21 |
| insight_global | 0.30 |
| predicate_relax | 0.46 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.18 | 0.23 | 0.24 | 0.45 |
| ('GP', 'current') | 0.01 | 0.03 | 0.01 | 0.03 | 0.06 |
| ('GP', 'goal_recog') | 0.18 | 0.30 | 0.48 | 0.64 | 0.79 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.01 | 0.06 | 0.07 | 0.07 | 0.12 |
| ('GP', 'random') | 0.01 | 0.02 | 0.00 | 0.00 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1352.00 | 0.31 | 0.78 | 0.12 | 0.73 | 0.32 | 0.47 | 0.99 |
| current | 1384.00 | 0.91 | 0.10 | 1.00 | 0.07 | 1.00 | 0.05 | 1.00 |
| goal_recog | 3332.00 | 0.24 | 0.93 | 0.15 | 0.76 | 0.46 | 0.51 | 1.00 |
| insight_generic | 3332.00 | 0.93 | 0.05 | 0.18 | 0.08 | 0.45 | 0.07 | 1.00 |
| insight_global | 3332.00 | 0.88 | 0.08 | 0.18 | 0.18 | 0.45 | 0.13 | 1.00 |
| predicate_relax | 1384.00 | 0.80 | 0.18 | 0.20 | 0.21 | 0.48 | 0.15 | 1.00 |
| random | 3332.00 | 0.99 | 0.01 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.35 | 0.47 |
| current | 0.05 | 0.01 | 0.94 |
| goal_recog | 0.27 | 0.33 | 0.40 |
| insight_generic | 0.01 | 0.39 | 0.59 |
| insight_global | 0.03 | 0.91 | 0.06 |
| predicate_relax | 0.06 | 0.09 | 0.85 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       290    0.466      0.556

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

