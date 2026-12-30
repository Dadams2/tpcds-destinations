# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=128 sessions; best trajectory goal_recog 0.42 vs best reference insight_global 0.07 (gap +0.35, p=1.21e-13); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.08 |
| goal_recog | 0.58 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.12 |
| random | 0.05 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.11 |
| goal_recog | 0.66 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.18 |
| random | 0.07 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.53 |
| goal_recog | 0.73 |
| insight_generic | 0.21 |
| insight_global | 0.27 |
| predicate_relax | 0.55 |
| random | 0.45 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.10 | 0.26 | 0.27 | 0.33 | 0.49 |
| ('GP', 'current') | 0.02 | 0.03 | 0.02 | 0.05 | 0.09 |
| ('GP', 'goal_recog') | 0.20 | 0.36 | 0.47 | 0.59 | 0.65 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.04 | 0.05 | 0.08 | 0.07 | 0.11 |
| ('GP', 'random') | 0.00 | 0.01 | 0.02 | 0.01 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1485.00 | 0.26 | 0.85 | 0.09 | 0.74 | 0.30 | 0.57 | 0.99 |
| current | 1493.00 | 0.94 | 0.07 | 1.00 | 0.04 | 1.00 | 0.06 | 1.00 |
| goal_recog | 3078.00 | 0.23 | 0.90 | 0.12 | 0.75 | 0.52 | 0.53 | 1.00 |
| insight_generic | 3078.00 | 0.92 | 0.06 | 0.29 | 0.07 | 0.46 | 0.07 | 1.00 |
| insight_global | 3078.00 | 0.92 | 0.06 | 0.29 | 0.07 | 0.46 | 0.10 | 1.00 |
| predicate_relax | 1493.00 | 0.82 | 0.23 | 0.27 | 0.19 | 1.00 | 0.13 | 1.00 |
| random | 3078.00 | 0.99 | 0.02 | 0.93 | 0.01 | 0.93 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.33 | 0.44 |
| current | 0.06 | 0.01 | 0.93 |
| goal_recog | 0.23 | 0.29 | 0.48 |
| insight_generic | 0.01 | 0.36 | 0.62 |
| insight_global | 0.02 | 0.91 | 0.06 |
| predicate_relax | 0.09 | 0.07 | 0.84 |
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
    GP   NaN       290    0.445      0.662

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

