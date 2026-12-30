# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=276 sessions; best trajectory goal_recog 0.67 vs best reference insight_global 0.08 (gap +0.58, p=2.1e-36); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.08 |
| goal_recog | 0.78 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.18 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| current | 0.11 |
| goal_recog | 0.79 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.23 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.44 |
| goal_recog | 0.83 |
| insight_generic | 0.27 |
| insight_global | 0.28 |
| predicate_relax | 0.49 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.29 | 0.31 | 0.35 | 0.39 | 0.47 |
| ('GP', 'current') | 0.09 | 0.06 | 0.05 | 0.07 | 0.10 |
| ('GP', 'goal_recog') | 0.55 | 0.62 | 0.69 | 0.74 | 0.79 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.10 | 0.09 | 0.12 | 0.13 | 0.17 |
| ('GP', 'random') | 0.02 | 0.02 | 0.03 | 0.05 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5035.00 | 0.27 | 0.81 | 0.16 | 0.75 | 0.36 | 0.55 | 1.00 |
| current | 5268.00 | 0.93 | 0.07 | 1.00 | 0.08 | 1.00 | 0.08 | 1.00 |
| goal_recog | 10747.00 | 0.09 | 0.99 | 0.11 | 0.94 | 0.43 | 0.74 | 1.00 |
| insight_generic | 10747.00 | 0.95 | 0.06 | 0.30 | 0.04 | 0.50 | 0.04 | 1.00 |
| insight_global | 10747.00 | 0.95 | 0.06 | 0.30 | 0.05 | 0.50 | 0.06 | 1.00 |
| predicate_relax | 5268.00 | 0.76 | 0.25 | 0.21 | 0.24 | 0.47 | 0.19 | 1.00 |
| random | 10747.00 | 0.98 | 0.02 | 0.91 | 0.01 | 0.91 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.23 | 0.37 | 0.40 |
| current | 0.08 | 0.02 | 0.91 |
| goal_recog | 0.32 | 0.33 | 0.35 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.01 | 0.82 | 0.16 |
| predicate_relax | 0.10 | 0.11 | 0.79 |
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
    GP   NaN       313    0.968      0.615

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

