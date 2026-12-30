# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=116 sessions; best trajectory goal_recog 0.30 vs best reference insight_global 0.05 (gap +0.25, p=3.49e-09); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.03 |
| goal_recog | 0.36 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.12 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.08 |
| goal_recog | 0.55 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.18 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.39 |
| goal_recog | 0.55 |
| insight_generic | 0.23 |
| insight_global | 0.26 |
| predicate_relax | 0.42 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.26 | 0.28 | 0.26 | 0.34 | 0.48 |
| ('GP', 'current') | 0.05 | 0.05 | 0.04 | 0.06 | 0.07 |
| ('GP', 'goal_recog') | 0.27 | 0.32 | 0.36 | 0.42 | 0.52 |
| ('GP', 'insight_generic') | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.07 | 0.06 | 0.10 | 0.11 | 0.17 |
| ('GP', 'random') | 0.01 | 0.00 | 0.02 | 0.02 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 827.00 | 0.47 | 0.58 | 0.17 | 0.57 | 0.30 | 0.35 | 0.99 |
| current | 848.00 | 0.94 | 0.01 | 1.00 | 0.08 | 1.00 | 0.07 | 1.00 |
| goal_recog | 1462.00 | 0.58 | 0.46 | 0.15 | 0.35 | 0.42 | 0.29 | 1.00 |
| insight_generic | 1462.00 | 0.99 | 0.00 | 0.26 | 0.00 | 0.57 | 0.02 | 1.00 |
| insight_global | 1462.00 | 0.98 | 0.00 | 0.26 | 0.02 | 0.57 | 0.03 | 1.00 |
| predicate_relax | 848.00 | 0.81 | 0.18 | 0.24 | 0.19 | 0.50 | 0.16 | 1.00 |
| random | 1462.00 | 0.99 | 0.01 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.33 | 0.53 |
| current | 0.07 | 0.06 | 0.88 |
| goal_recog | 0.13 | 0.35 | 0.52 |
| insight_generic | 0.00 | 0.43 | 0.57 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.06 | 0.12 | 0.81 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       161    0.807      0.676

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

