# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=25 sessions; best trajectory goal_recog 0.64 vs best reference current 0.14 (gap +0.51, p=0.000415); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.16 |
| goal_recog | 0.68 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.24 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.94 |
| current | 0.16 |
| goal_recog | 0.71 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.26 |
| random | 0.10 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.48 |
| goal_recog | 0.64 |
| insight_generic | 0.18 |
| insight_global | 0.18 |
| predicate_relax | 0.52 |
| random | 0.39 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.52 | 0.52 | 0.84 | 0.90 | 0.94 |
| ('GP', 'current') | 0.10 | 0.10 | 0.13 | 0.16 | 0.16 |
| ('GP', 'goal_recog') | 0.68 | 0.68 | 0.71 | 0.71 | 0.71 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.23 | 0.26 | 0.26 |
| ('GP', 'random') | 0.00 | 0.00 | 0.10 | 0.10 | 0.10 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 28.00 | 0.06 | 1.00 | 0.16 | 0.93 | 0.38 | 0.79 | 0.92 |
| current | 30.00 | 0.81 | 0.25 | 1.00 | 0.13 | 1.00 | 0.17 | 1.00 |
| goal_recog | 48.00 | 0.47 | 0.58 | 0.33 | 0.38 | 0.63 | 0.60 | 0.99 |
| insight_generic | 48.00 | 0.89 | 0.08 | 0.29 | 0.17 | 0.50 | 0.08 | 1.00 |
| insight_global | 48.00 | 0.89 | 0.08 | 0.29 | 0.17 | 0.50 | 0.08 | 1.00 |
| predicate_relax | 30.00 | 0.81 | 0.25 | 0.32 | 0.27 | 1.00 | 0.23 | 1.00 |
| random | 48.00 | 1.00 | 0.00 | 0.90 | 0.00 | 0.90 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.30 | 0.24 | 0.46 |
| current | 0.17 | 0.00 | 0.83 |
| goal_recog | 0.25 | 0.20 | 0.55 |
| insight_generic | 0.02 | 0.43 | 0.55 |
| insight_global | 0.02 | 0.77 | 0.22 |
| predicate_relax | 0.12 | 0.00 | 0.88 |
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
    GP   NaN       313    0.166      0.539

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

