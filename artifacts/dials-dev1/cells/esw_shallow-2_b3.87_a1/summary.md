# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=110 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.09 (gap +0.20, p=2.87e-05); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.05 |
| goal_recog | 0.41 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.08 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.05 |
| goal_recog | 0.51 |
| insight_generic | 0.04 |
| insight_global | 0.09 |
| predicate_relax | 0.11 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.43 |
| goal_recog | 0.55 |
| insight_generic | 0.25 |
| insight_global | 0.30 |
| predicate_relax | 0.45 |
| random | 0.35 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.12 | 0.13 | 0.19 | 0.27 | 0.44 |
| ('GP', 'current') | 0.04 | 0.03 | 0.03 | 0.03 | 0.04 |
| ('GP', 'goal_recog') | 0.24 | 0.26 | 0.30 | 0.39 | 0.49 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.04 | 0.04 | 0.07 | 0.08 | 0.09 |
| ('GP', 'random') | 0.01 | 0.00 | 0.03 | 0.01 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 564.00 | 0.58 | 0.53 | 0.15 | 0.43 | 0.32 | 0.24 | 0.99 |
| current | 570.00 | 0.94 | 0.06 | 1.00 | 0.07 | 1.00 | 0.05 | 1.00 |
| goal_recog | 1448.00 | 0.83 | 0.13 | 0.42 | 0.19 | 0.66 | 0.23 | 1.00 |
| insight_generic | 1448.00 | 0.95 | 0.09 | 0.26 | 0.07 | 0.49 | 0.04 | 1.00 |
| insight_global | 1448.00 | 0.94 | 0.09 | 0.26 | 0.09 | 0.49 | 0.07 | 1.00 |
| predicate_relax | 570.00 | 0.82 | 0.19 | 0.28 | 0.19 | 0.84 | 0.15 | 1.00 |
| random | 1448.00 | 0.99 | 0.01 | 0.86 | 0.01 | 0.86 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.70 | 0.20 |
| current | 0.05 | 0.46 | 0.49 |
| goal_recog | 0.09 | 0.68 | 0.23 |
| insight_generic | 0.01 | 0.46 | 0.54 |
| insight_global | 0.02 | 0.83 | 0.15 |
| predicate_relax | 0.05 | 0.40 | 0.55 |
| random | 0.00 | 0.15 | 0.85 |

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
    GP   NaN       161    0.702      0.574

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

