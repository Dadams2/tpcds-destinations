# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=36 sessions; best trajectory goal_recog 0.43 vs best reference insight_global 0.11 (gap +0.32, p=0.00044); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.06 |
| goal_recog | 0.50 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.11 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.82 |
| current | 0.12 |
| goal_recog | 0.60 |
| insight_generic | 0.05 |
| insight_global | 0.12 |
| predicate_relax | 0.23 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.39 |
| goal_recog | 0.61 |
| insight_generic | 0.24 |
| insight_global | 0.30 |
| predicate_relax | 0.41 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.25 | 0.28 | 0.38 | 0.53 |
| ('GP', 'current') | 0.07 | 0.03 | 0.10 | 0.10 | 0.10 |
| ('GP', 'goal_recog') | 0.53 | 0.38 | 0.47 | 0.45 | 0.53 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.05 | 0.10 | 0.10 | 0.10 | 0.15 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 346.00 | 0.48 | 0.49 | 0.25 | 0.53 | 0.39 | 0.38 | 0.99 |
| current | 359.00 | 0.97 | 0.03 | 1.00 | 0.02 | 1.00 | 0.04 | 1.00 |
| goal_recog | 858.00 | 0.45 | 0.56 | 0.18 | 0.54 | 0.52 | 0.41 | 1.00 |
| insight_generic | 858.00 | 0.97 | 0.08 | 0.20 | 0.04 | 0.48 | 0.02 | 1.00 |
| insight_global | 858.00 | 0.95 | 0.08 | 0.20 | 0.07 | 0.48 | 0.06 | 1.00 |
| predicate_relax | 359.00 | 0.95 | 0.03 | 0.23 | 0.06 | 0.48 | 0.07 | 1.00 |
| random | 858.00 | 0.99 | 0.00 | 0.92 | 0.01 | 0.92 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.39 | 0.44 |
| current | 0.04 | 0.03 | 0.92 |
| goal_recog | 0.13 | 0.30 | 0.57 |
| insight_generic | 0.01 | 0.27 | 0.72 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.04 | 0.10 | 0.86 |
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
    GP   NaN       300     0.15       0.33

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

