# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=2 sessions; best trajectory goal_recog 0.84 vs best reference current 0.50 (gap +0.34, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.50 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.50 |
| random | 0.50 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 1.00 |
| current | 0.50 |
| goal_recog | 1.00 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.50 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.40 |
| goal_recog | 0.90 |
| insight_generic | 0.30 |
| insight_global | 0.35 |
| predicate_relax | 0.40 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.50 | 0.50 | 1.00 | 0.50 |
| ('GP', 'current') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'goal_recog') | 0.50 | 0.50 | 1.00 | 1.00 | 1.00 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| ('GP', 'random') | 0.50 | 0.00 | 0.00 | 0.50 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 16.00 | 0.04 | 1.00 | 0.38 | 1.00 | 0.44 | 0.75 | 0.84 |
| current | 16.00 | 0.28 | 1.00 | 1.00 | 0.75 | 1.00 | 0.38 | 1.00 |
| goal_recog | 25.00 | 0.11 | 1.00 | 0.01 | 1.00 | 0.03 | 0.76 | 0.74 |
| insight_generic | 25.00 | 1.00 | 0.00 | 0.05 | 0.00 | 0.65 | 0.00 | 0.65 |
| insight_global | 25.00 | 1.00 | 0.00 | 0.05 | 0.00 | 0.65 | 0.00 | 0.65 |
| predicate_relax | 16.00 | 0.91 | 0.00 | 0.21 | 0.00 | 0.42 | 0.38 | 1.00 |
| random | 25.00 | 0.69 | 0.50 | 0.94 | 0.25 | 0.94 | 0.12 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.15 | 0.23 | 0.62 |
| current | 0.38 | 0.00 | 0.62 |
| goal_recog | 0.30 | 0.06 | 0.63 |
| insight_generic | 0.00 | 0.45 | 0.55 |
| insight_global | 0.00 | 0.54 | 0.46 |
| predicate_relax | 0.11 | 0.00 | 0.89 |
| random | 0.02 | 0.03 | 0.94 |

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
    GP   NaN        95    0.021      0.473

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

