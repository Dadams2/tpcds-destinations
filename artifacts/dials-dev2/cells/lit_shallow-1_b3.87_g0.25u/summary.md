# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=39 sessions; best trajectory attention_belief 0.30 vs best reference insight_global 0.10 (gap +0.19, p=0.0079); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.05 |
| goal_recog | 0.15 |
| insight_generic | 0.03 |
| insight_global | 0.10 |
| predicate_relax | 0.10 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.04 |
| goal_recog | 0.26 |
| insight_generic | 0.02 |
| insight_global | 0.09 |
| predicate_relax | 0.09 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.29 |
| goal_recog | 0.32 |
| insight_generic | 0.30 |
| insight_global | 0.32 |
| predicate_relax | 0.35 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.43 | 0.46 | 0.41 | 0.37 | 0.35 |
| ('GP', 'current') | 0.02 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.26 | 0.33 | 0.28 | 0.26 | 0.28 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.04 | 0.07 | 0.07 | 0.09 | 0.09 |
| ('GP', 'random') | 0.04 | 0.00 | 0.02 | 0.04 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 253.00 | 0.57 | 0.49 | 0.21 | 0.33 | 0.45 | 0.30 | 1.00 |
| current | 265.00 | 0.94 | 0.11 | 1.00 | 0.06 | 1.00 | 0.03 | 1.00 |
| goal_recog | 349.00 | 0.82 | 0.23 | 0.18 | 0.23 | 0.58 | 0.21 | 1.00 |
| insight_generic | 349.00 | 0.99 | 0.00 | 0.17 | 0.00 | 0.30 | 0.02 | 1.00 |
| insight_global | 349.00 | 0.95 | 0.00 | 0.17 | 0.07 | 0.30 | 0.09 | 1.00 |
| predicate_relax | 265.00 | 0.94 | 0.08 | 0.23 | 0.04 | 0.48 | 0.03 | 1.00 |
| random | 349.00 | 0.98 | 0.02 | 0.79 | 0.02 | 0.79 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.49 | 0.39 |
| current | 0.03 | 0.00 | 0.97 |
| goal_recog | 0.08 | 0.42 | 0.49 |
| insight_generic | 0.00 | 0.53 | 0.46 |
| insight_global | 0.02 | 0.75 | 0.23 |
| predicate_relax | 0.01 | 0.07 | 0.92 |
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
    GP   NaN       161    0.398      0.331

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

