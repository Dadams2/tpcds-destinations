# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=64 sessions; best trajectory goal_recog 0.36 vs best reference insight_global 0.09 (gap +0.27, p=1.55e-06); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.16 |
| current | 0.05 |
| goal_recog | 0.25 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.09 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.04 |
| goal_recog | 0.30 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.07 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.35 |
| goal_recog | 0.47 |
| insight_generic | 0.26 |
| insight_global | 0.28 |
| predicate_relax | 0.36 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.39 | 0.29 | 0.29 | 0.26 | 0.29 |
| ('GP', 'current') | 0.07 | 0.01 | 0.03 | 0.07 | 0.04 |
| ('GP', 'goal_recog') | 0.56 | 0.41 | 0.44 | 0.36 | 0.30 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.11 | 0.03 | 0.06 | 0.07 | 0.04 |
| ('GP', 'random') | 0.03 | 0.01 | 0.01 | 0.03 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 674.00 | 0.68 | 0.41 | 0.17 | 0.36 | 0.40 | 0.20 | 0.99 |
| current | 698.00 | 0.94 | 0.08 | 1.00 | 0.04 | 1.00 | 0.05 | 1.00 |
| goal_recog | 1658.00 | 0.88 | 0.08 | 0.12 | 0.16 | 0.43 | 0.23 | 1.00 |
| insight_generic | 1658.00 | 0.96 | 0.00 | 0.28 | 0.05 | 0.48 | 0.06 | 1.00 |
| insight_global | 1658.00 | 0.96 | 0.00 | 0.28 | 0.05 | 0.48 | 0.07 | 1.00 |
| predicate_relax | 698.00 | 0.93 | 0.07 | 0.23 | 0.06 | 0.49 | 0.08 | 1.00 |
| random | 1658.00 | 0.99 | 0.01 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.52 | 0.39 |
| current | 0.05 | 0.02 | 0.92 |
| goal_recog | 0.09 | 0.45 | 0.46 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.02 | 0.77 | 0.21 |
| predicate_relax | 0.04 | 0.15 | 0.82 |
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
    GP   NaN       313    0.291      0.262

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

