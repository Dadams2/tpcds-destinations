# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=19 sessions; best trajectory goal_recog 0.32 vs best reference insight_global 0.05 (gap +0.27, p=0.0122); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.00 |
| goal_recog | 0.47 |
| insight_generic | 0.00 |
| insight_global | 0.05 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.00 |
| goal_recog | 0.63 |
| insight_generic | 0.00 |
| insight_global | 0.05 |
| predicate_relax | 0.21 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.41 |
| goal_recog | 0.78 |
| insight_generic | 0.22 |
| insight_global | 0.25 |
| predicate_relax | 0.40 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.10 | 0.10 | 0.16 | 0.37 | 0.42 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'goal_recog') | 0.10 | 0.21 | 0.37 | 0.42 | 0.63 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.05 | 0.00 | 0.00 | 0.00 | 0.16 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.05 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 194.00 | 0.62 | 0.38 | 0.16 | 0.43 | 0.38 | 0.28 | 0.99 |
| current | 207.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 506.00 | 0.58 | 0.41 | 0.10 | 0.46 | 0.48 | 0.35 | 1.00 |
| insight_generic | 506.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.28 | 0.00 | 1.00 |
| insight_global | 506.00 | 0.94 | 0.00 | 0.28 | 0.00 | 0.28 | 0.24 | 1.00 |
| predicate_relax | 207.00 | 0.94 | 0.08 | 0.26 | 0.07 | 0.47 | 0.04 | 1.00 |
| random | 506.00 | 1.00 | 0.00 | 0.93 | 0.00 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.11 | 0.39 | 0.49 |
| current | 0.00 | 0.01 | 0.99 |
| goal_recog | 0.14 | 0.30 | 0.55 |
| insight_generic | 0.00 | 0.43 | 0.57 |
| insight_global | 0.10 | 0.77 | 0.14 |
| predicate_relax | 0.01 | 0.08 | 0.90 |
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
    GP   NaN       229    0.083      0.305

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

