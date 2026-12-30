# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=58 sessions; best trajectory goal_recog 0.21 vs best reference insight_generic 0.03 (gap +0.18, p=0.000151); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.17 |
| current | 0.02 |
| goal_recog | 0.22 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.31 |
| current | 0.03 |
| goal_recog | 0.34 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.26 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.37 |
| goal_recog | 0.47 |
| insight_generic | 0.24 |
| insight_global | 0.25 |
| predicate_relax | 0.39 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.05 | 0.14 | 0.11 | 0.18 | 0.27 |
| ('GP', 'current') | 0.00 | 0.03 | 0.05 | 0.03 | 0.03 |
| ('GP', 'goal_recog') | 0.13 | 0.21 | 0.24 | 0.26 | 0.31 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.00 | 0.10 | 0.13 | 0.13 | 0.26 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 188.00 | 0.47 | 0.62 | 0.13 | 0.50 | 0.35 | 0.29 | 0.99 |
| current | 189.00 | 0.93 | 0.02 | 1.00 | 0.12 | 1.00 | 0.10 | 1.00 |
| goal_recog | 491.00 | 0.69 | 0.33 | 0.26 | 0.31 | 0.55 | 0.23 | 1.00 |
| insight_generic | 491.00 | 0.95 | 0.10 | 0.17 | 0.05 | 0.30 | 0.04 | 1.00 |
| insight_global | 491.00 | 0.95 | 0.10 | 0.17 | 0.05 | 0.30 | 0.04 | 1.00 |
| predicate_relax | 189.00 | 0.69 | 0.34 | 0.17 | 0.28 | 0.40 | 0.22 | 1.00 |
| random | 491.00 | 0.99 | 0.00 | 0.88 | 0.02 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.36 | 0.50 |
| current | 0.10 | 0.00 | 0.90 |
| goal_recog | 0.10 | 0.47 | 0.43 |
| insight_generic | 0.01 | 0.56 | 0.43 |
| insight_global | 0.01 | 0.78 | 0.21 |
| predicate_relax | 0.12 | 0.14 | 0.73 |
| random | 0.00 | 0.02 | 0.97 |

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
    GP   NaN       161    0.385       0.48

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

