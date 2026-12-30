# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=166 sessions; best trajectory goal_recog 0.65 vs best reference insight_global 0.11 (gap +0.55, p=1.15e-21); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.09 |
| goal_recog | 0.63 |
| insight_generic | 0.08 |
| insight_global | 0.11 |
| predicate_relax | 0.14 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.11 |
| goal_recog | 0.65 |
| insight_generic | 0.08 |
| insight_global | 0.11 |
| predicate_relax | 0.18 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.54 |
| goal_recog | 0.70 |
| insight_generic | 0.23 |
| insight_global | 0.32 |
| predicate_relax | 0.57 |
| random | 0.45 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.67 | 0.53 | 0.46 | 0.46 | 0.60 |
| ('GP', 'current') | 0.11 | 0.07 | 0.09 | 0.06 | 0.09 |
| ('GP', 'goal_recog') | 0.74 | 0.68 | 0.64 | 0.62 | 0.62 |
| ('GP', 'insight_generic') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.12 | 0.12 | 0.11 | 0.10 | 0.12 |
| ('GP', 'random') | 0.04 | 0.03 | 0.03 | 0.02 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2211.00 | 0.14 | 0.90 | 0.14 | 0.83 | 0.35 | 0.67 | 1.00 |
| current | 2239.00 | 0.86 | 0.14 | 1.00 | 0.11 | 1.00 | 0.11 | 1.00 |
| goal_recog | 3649.00 | 0.29 | 0.80 | 0.34 | 0.66 | 0.70 | 0.62 | 1.00 |
| insight_generic | 3649.00 | 0.91 | 0.10 | 0.28 | 0.12 | 0.45 | 0.10 | 1.00 |
| insight_global | 3649.00 | 0.90 | 0.10 | 0.28 | 0.13 | 0.45 | 0.13 | 1.00 |
| predicate_relax | 2239.00 | 0.78 | 0.25 | 0.25 | 0.23 | 1.00 | 0.17 | 1.00 |
| random | 3649.00 | 0.98 | 0.03 | 0.90 | 0.02 | 0.90 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.31 | 0.29 | 0.40 |
| current | 0.11 | 0.01 | 0.88 |
| goal_recog | 0.28 | 0.27 | 0.45 |
| insight_generic | 0.02 | 0.37 | 0.61 |
| insight_global | 0.03 | 0.91 | 0.06 |
| predicate_relax | 0.11 | 0.04 | 0.84 |
| random | 0.01 | 0.03 | 0.97 |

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
    GP   NaN       290    0.672      0.617

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

