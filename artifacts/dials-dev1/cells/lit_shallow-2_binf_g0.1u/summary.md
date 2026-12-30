# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=49 sessions; best trajectory goal_recog 0.22 vs best reference insight_global 0.06 (gap +0.15, p=0.00545); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.18 |
| current | 0.00 |
| goal_recog | 0.27 |
| insight_generic | 0.04 |
| insight_global | 0.06 |
| predicate_relax | 0.08 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.04 |
| goal_recog | 0.34 |
| insight_generic | 0.04 |
| insight_global | 0.06 |
| predicate_relax | 0.26 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.33 |
| goal_recog | 0.45 |
| insight_generic | 0.25 |
| insight_global | 0.27 |
| predicate_relax | 0.36 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.02 | 0.13 | 0.15 | 0.21 | 0.30 |
| ('GP', 'current') | 0.00 | 0.02 | 0.06 | 0.02 | 0.04 |
| ('GP', 'goal_recog') | 0.07 | 0.21 | 0.26 | 0.30 | 0.32 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.00 | 0.06 | 0.15 | 0.11 | 0.26 |
| ('GP', 'random') | 0.00 | 0.00 | 0.04 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 148.00 | 0.45 | 0.65 | 0.13 | 0.46 | 0.32 | 0.32 | 1.00 |
| current | 151.00 | 0.95 | 0.00 | 1.00 | 0.01 | 1.00 | 0.11 | 1.00 |
| goal_recog | 397.00 | 0.68 | 0.35 | 0.32 | 0.29 | 0.57 | 0.21 | 1.00 |
| insight_generic | 397.00 | 0.95 | 0.12 | 0.17 | 0.06 | 0.30 | 0.04 | 1.00 |
| insight_global | 397.00 | 0.94 | 0.12 | 0.17 | 0.06 | 0.30 | 0.08 | 1.00 |
| predicate_relax | 151.00 | 0.66 | 0.40 | 0.21 | 0.32 | 0.45 | 0.21 | 1.00 |
| random | 397.00 | 0.99 | 0.00 | 0.88 | 0.01 | 0.88 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.48 | 0.38 |
| current | 0.11 | 0.03 | 0.86 |
| goal_recog | 0.10 | 0.44 | 0.46 |
| insight_generic | 0.01 | 0.55 | 0.45 |
| insight_global | 0.03 | 0.79 | 0.18 |
| predicate_relax | 0.14 | 0.13 | 0.73 |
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
    GP   NaN       161    0.329      0.479

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

