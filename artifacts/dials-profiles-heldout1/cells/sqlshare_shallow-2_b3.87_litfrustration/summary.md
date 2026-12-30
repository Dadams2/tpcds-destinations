# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory goal_recog 0.24 vs best reference current 0.03 (gap +0.21, p=0.00781); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.00 |
| goal_recog | 0.24 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.06 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.11 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.44 |
| goal_recog | 0.55 |
| insight_generic | 0.15 |
| insight_global | 0.18 |
| predicate_relax | 0.44 |
| random | 0.40 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.28 | 0.22 | 0.17 | 0.39 | 0.50 |
| ('GP', 'current') | 0.11 | 0.11 | 0.06 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.33 | 0.22 | 0.33 | 0.39 | 0.50 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.11 | 0.11 | 0.11 | 0.06 | 0.11 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 36.00 | 0.39 | 0.67 | 0.29 | 0.67 | 0.34 | 0.33 | 0.83 |
| current | 36.00 | 0.88 | 0.11 | 1.00 | 0.06 | 1.00 | 0.03 | 1.00 |
| goal_recog | 72.00 | 0.62 | 0.56 | 0.40 | 0.33 | 0.52 | 0.22 | 0.97 |
| insight_generic | 72.00 | 1.00 | 0.00 | 0.27 | 0.00 | 0.70 | 0.00 | 1.00 |
| insight_global | 72.00 | 1.00 | 0.00 | 0.27 | 0.00 | 0.70 | 0.00 | 1.00 |
| predicate_relax | 36.00 | 0.89 | 0.11 | 0.53 | 0.11 | 1.00 | 0.06 | 1.00 |
| random | 72.00 | 1.00 | 0.00 | 0.94 | 0.00 | 0.94 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.29 | 0.63 |
| current | 0.03 | 0.00 | 0.97 |
| goal_recog | 0.07 | 0.24 | 0.69 |
| insight_generic | 0.00 | 0.33 | 0.67 |
| insight_global | 0.00 | 0.89 | 0.11 |
| predicate_relax | 0.03 | 0.08 | 0.89 |
| random | 0.00 | 0.01 | 0.99 |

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
    GP   NaN       290    0.062      0.604

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

