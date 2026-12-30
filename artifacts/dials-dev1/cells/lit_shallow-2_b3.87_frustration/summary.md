# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=45 sessions; best trajectory goal_recog 0.23 vs best reference insight_global 0.04 (gap +0.19, p=0.00493); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.02 |
| goal_recog | 0.31 |
| insight_generic | 0.00 |
| insight_global | 0.04 |
| predicate_relax | 0.02 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.68 |
| current | 0.08 |
| goal_recog | 0.64 |
| insight_generic | 0.00 |
| insight_global | 0.04 |
| predicate_relax | 0.10 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.37 |
| goal_recog | 0.56 |
| insight_generic | 0.23 |
| insight_global | 0.25 |
| predicate_relax | 0.39 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.14 | 0.26 | 0.40 | 0.64 |
| ('GP', 'current') | 0.02 | 0.02 | 0.04 | 0.06 | 0.08 |
| ('GP', 'goal_recog') | 0.10 | 0.16 | 0.34 | 0.46 | 0.64 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.02 | 0.02 | 0.04 | 0.08 | 0.12 |
| ('GP', 'random') | 0.00 | 0.04 | 0.04 | 0.02 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 103.00 | 0.34 | 0.54 | 0.18 | 0.73 | 0.37 | 0.52 | 0.95 |
| current | 103.00 | 0.96 | 0.00 | 1.00 | 0.10 | 1.00 | 0.05 | 1.00 |
| goal_recog | 273.00 | 0.53 | 0.54 | 0.53 | 0.52 | 0.78 | 0.26 | 0.99 |
| insight_generic | 273.00 | 1.00 | 0.00 | 0.18 | 0.00 | 0.51 | 0.00 | 1.00 |
| insight_global | 273.00 | 0.99 | 0.00 | 0.18 | 0.02 | 0.51 | 0.06 | 1.00 |
| predicate_relax | 103.00 | 0.90 | 0.12 | 0.19 | 0.08 | 0.49 | 0.09 | 1.00 |
| random | 273.00 | 0.97 | 0.03 | 0.88 | 0.03 | 0.88 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.18 | 0.48 | 0.35 |
| current | 0.05 | 0.11 | 0.84 |
| goal_recog | 0.13 | 0.36 | 0.52 |
| insight_generic | 0.00 | 0.51 | 0.49 |
| insight_global | 0.01 | 0.81 | 0.17 |
| predicate_relax | 0.05 | 0.13 | 0.82 |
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
    GP   NaN       161    0.311      0.636

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

