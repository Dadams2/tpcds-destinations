# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=75 sessions; best trajectory goal_recog 0.28 vs best reference insight_global 0.09 (gap +0.18, p=3.74e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.09 |
| current | 0.03 |
| goal_recog | 0.15 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.04 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.04 |
| goal_recog | 0.19 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.05 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.30 |
| goal_recog | 0.38 |
| insight_generic | 0.22 |
| insight_global | 0.29 |
| predicate_relax | 0.31 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.28 | 0.18 | 0.15 | 0.13 | 0.20 |
| ('GP', 'current') | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 |
| ('GP', 'goal_recog') | 0.40 | 0.39 | 0.31 | 0.22 | 0.18 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.05 | 0.06 | 0.05 | 0.04 | 0.06 |
| ('GP', 'random') | 0.00 | 0.00 | 0.01 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 719.00 | 0.76 | 0.33 | 0.16 | 0.29 | 0.41 | 0.16 | 0.96 |
| current | 742.00 | 0.98 | 0.02 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 1941.00 | 0.91 | 0.04 | 0.17 | 0.10 | 0.47 | 0.18 | 1.00 |
| insight_generic | 1941.00 | 0.95 | 0.06 | 0.29 | 0.03 | 0.36 | 0.06 | 1.00 |
| insight_global | 1941.00 | 0.85 | 0.15 | 0.29 | 0.19 | 0.36 | 0.14 | 1.00 |
| predicate_relax | 742.00 | 0.97 | 0.03 | 0.23 | 0.04 | 0.52 | 0.03 | 1.00 |
| random | 1941.00 | 0.99 | 0.01 | 0.91 | 0.01 | 0.91 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.06 | 0.48 | 0.46 |
| current | 0.01 | 0.01 | 0.97 |
| goal_recog | 0.05 | 0.41 | 0.54 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.03 | 0.92 | 0.05 |
| predicate_relax | 0.02 | 0.13 | 0.85 |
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
    GP   NaN       290    0.338      0.235

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

