# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=279 sessions; best trajectory goal_recog 0.36 vs best reference insight_global 0.08 (gap +0.27, p=5.95e-21); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.05 |
| goal_recog | 0.38 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.11 |
| goal_recog | 0.52 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.22 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.41 |
| goal_recog | 0.56 |
| insight_generic | 0.26 |
| insight_global | 0.33 |
| predicate_relax | 0.45 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.18 | 0.24 | 0.28 | 0.28 | 0.46 |
| ('GP', 'current') | 0.04 | 0.05 | 0.06 | 0.07 | 0.10 |
| ('GP', 'goal_recog') | 0.29 | 0.36 | 0.42 | 0.39 | 0.49 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.05 | 0.08 | 0.10 | 0.10 | 0.19 |
| ('GP', 'random') | 0.02 | 0.02 | 0.01 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 2724.00 | 0.49 | 0.53 | 0.13 | 0.48 | 0.32 | 0.39 | 1.00 |
| current | 2857.00 | 0.92 | 0.10 | 1.00 | 0.09 | 1.00 | 0.07 | 1.00 |
| goal_recog | 4291.00 | 0.43 | 0.65 | 0.28 | 0.54 | 0.62 | 0.40 | 1.00 |
| insight_generic | 4291.00 | 0.97 | 0.00 | 0.32 | 0.06 | 0.49 | 0.05 | 1.00 |
| insight_global | 4291.00 | 0.94 | 0.02 | 0.32 | 0.08 | 0.49 | 0.09 | 1.00 |
| predicate_relax | 2857.00 | 0.82 | 0.15 | 0.18 | 0.16 | 0.41 | 0.14 | 1.00 |
| random | 4291.00 | 0.99 | 0.01 | 0.80 | 0.01 | 0.80 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.42 | 0.44 |
| current | 0.07 | 0.08 | 0.85 |
| goal_recog | 0.15 | 0.42 | 0.43 |
| insight_generic | 0.01 | 0.30 | 0.69 |
| insight_global | 0.02 | 0.62 | 0.36 |
| predicate_relax | 0.06 | 0.13 | 0.81 |
| random | 0.00 | 0.05 | 0.94 |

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
    GP   NaN       321    0.903      0.643

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

