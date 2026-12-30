# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=12 sessions; best trajectory goal_recog 0.34 vs best reference current 0.06 (gap +0.28, p=0.0547); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.08 |
| current | 0.00 |
| goal_recog | 0.33 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.08 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.08 |
| goal_recog | 0.33 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.25 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.34 |
| goal_recog | 0.60 |
| insight_generic | 0.18 |
| insight_global | 0.23 |
| predicate_relax | 0.36 |
| random | 0.22 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.25 | 0.25 | 0.25 | 0.17 | 0.17 |
| ('GP', 'current') | 0.00 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.25 | 0.25 | 0.50 | 0.50 | 0.25 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.08 | 0.17 | 0.08 | 0.08 |
| ('GP', 'random') | 0.08 | 0.00 | 0.08 | 0.00 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 107.00 | 0.42 | 0.67 | 0.14 | 0.48 | 0.30 | 0.35 | 0.99 |
| current | 107.00 | 0.88 | 0.00 | 1.00 | 0.20 | 1.00 | 0.14 | 1.00 |
| goal_recog | 210.00 | 0.58 | 0.40 | 0.29 | 0.39 | 0.58 | 0.41 | 1.00 |
| insight_generic | 210.00 | 1.00 | 0.00 | 0.53 | 0.00 | 0.53 | 0.00 | 1.00 |
| insight_global | 210.00 | 1.00 | 0.00 | 0.53 | 0.00 | 0.53 | 0.00 | 1.00 |
| predicate_relax | 107.00 | 0.85 | 0.22 | 0.22 | 0.17 | 0.44 | 0.15 | 1.00 |
| random | 210.00 | 0.97 | 0.02 | 0.91 | 0.03 | 0.91 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.21 | 0.27 | 0.52 |
| current | 0.14 | 0.00 | 0.86 |
| goal_recog | 0.29 | 0.16 | 0.56 |
| insight_generic | 0.00 | 0.46 | 0.54 |
| insight_global | 0.00 | 0.75 | 0.25 |
| predicate_relax | 0.06 | 0.09 | 0.85 |
| random | 0.01 | 0.02 | 0.98 |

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
    GP   NaN       161    0.075        0.3

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

