# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=37 sessions; best trajectory goal_recog 0.15 vs best reference insight_global 0.05 (gap +0.10, p=0.105); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.08 |
| current | 0.08 |
| goal_recog | 0.16 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.08 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.00 |
| goal_recog | 0.08 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.16 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.36 |
| current | 0.37 |
| goal_recog | 0.43 |
| insight_generic | 0.22 |
| insight_global | 0.26 |
| predicate_relax | 0.36 |
| random | 0.27 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.05 | 0.13 | 0.05 | 0.05 | 0.03 |
| ('GP', 'current') | 0.03 | 0.03 | 0.03 | 0.05 | 0.00 |
| ('GP', 'goal_recog') | 0.08 | 0.16 | 0.13 | 0.13 | 0.08 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.03 | 0.03 | 0.05 | 0.08 | 0.10 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.03 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 109.00 | 0.73 | 0.33 | 0.18 | 0.26 | 0.33 | 0.16 | 0.99 |
| current | 109.00 | 0.95 | 0.04 | 1.00 | 0.04 | 1.00 | 0.07 | 1.00 |
| goal_recog | 301.00 | 0.87 | 0.12 | 0.28 | 0.15 | 0.56 | 0.11 | 1.00 |
| insight_generic | 301.00 | 0.98 | 0.00 | 0.17 | 0.05 | 0.38 | 0.02 | 1.00 |
| insight_global | 301.00 | 0.97 | 0.00 | 0.17 | 0.07 | 0.38 | 0.03 | 1.00 |
| predicate_relax | 109.00 | 0.92 | 0.11 | 0.17 | 0.07 | 0.40 | 0.07 | 1.00 |
| random | 301.00 | 0.99 | 0.01 | 0.88 | 0.01 | 0.88 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.46 | 0.47 |
| current | 0.07 | 0.02 | 0.91 |
| goal_recog | 0.04 | 0.44 | 0.51 |
| insight_generic | 0.01 | 0.53 | 0.47 |
| insight_global | 0.01 | 0.81 | 0.18 |
| predicate_relax | 0.04 | 0.29 | 0.68 |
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
    GP   NaN       161    0.236      0.248

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

