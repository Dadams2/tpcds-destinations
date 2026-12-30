# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=36 sessions; best trajectory goal_recog 0.27 vs best reference current 0.04 (gap +0.23, p=0.00122); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.08 |
| goal_recog | 0.22 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.13 |
| current | 0.05 |
| goal_recog | 0.15 |
| insight_generic | 0.03 |
| insight_global | 0.03 |
| predicate_relax | 0.10 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.37 |
| goal_recog | 0.44 |
| insight_generic | 0.25 |
| insight_global | 0.27 |
| predicate_relax | 0.38 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.23 | 0.23 | 0.13 | 0.18 | 0.15 |
| ('GP', 'current') | 0.03 | 0.03 | 0.05 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.31 | 0.26 | 0.20 | 0.18 | 0.15 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'predicate_relax') | 0.03 | 0.03 | 0.05 | 0.15 | 0.13 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 146.00 | 0.72 | 0.33 | 0.18 | 0.19 | 0.38 | 0.12 | 0.98 |
| current | 149.00 | 0.97 | 0.00 | 1.00 | 0.05 | 1.00 | 0.03 | 1.00 |
| goal_recog | 299.00 | 0.96 | 0.01 | 0.15 | 0.05 | 0.54 | 0.08 | 0.99 |
| insight_generic | 299.00 | 0.99 | 0.00 | 0.30 | 0.00 | 0.38 | 0.02 | 1.00 |
| insight_global | 299.00 | 0.99 | 0.00 | 0.30 | 0.00 | 0.38 | 0.02 | 1.00 |
| predicate_relax | 149.00 | 0.90 | 0.08 | 0.21 | 0.10 | 0.41 | 0.07 | 1.00 |
| random | 299.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.06 | 0.43 | 0.50 |
| current | 0.03 | 0.02 | 0.95 |
| goal_recog | 0.03 | 0.49 | 0.48 |
| insight_generic | 0.00 | 0.44 | 0.56 |
| insight_global | 0.00 | 0.77 | 0.23 |
| predicate_relax | 0.02 | 0.10 | 0.88 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       161    0.242      0.244

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

