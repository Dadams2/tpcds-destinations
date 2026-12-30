# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=3 sessions; best trajectory goal_recog 0.78 vs best reference insight_global 0.67 (gap +0.11, p=1); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.67 |
| current | 0.00 |
| goal_recog | 1.00 |
| insight_generic | 0.33 |
| insight_global | 0.67 |
| predicate_relax | 0.33 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.40 |
| goal_recog | 1.00 |
| insight_generic | 0.40 |
| insight_global | 0.60 |
| predicate_relax | 0.40 |
| random | 0.20 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.30 |
| current | 0.40 |
| goal_recog | 0.60 |
| insight_generic | 0.53 |
| insight_global | 0.87 |
| predicate_relax | 0.63 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 |
| ('GP', 'current') | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 |
| ('GP', 'goal_recog') | 0.80 | 0.80 | 0.80 | 1.00 | 1.00 |
| ('GP', 'insight_generic') | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 |
| ('GP', 'insight_global') | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 |
| ('GP', 'predicate_relax') | 0.60 | 0.40 | 0.60 | 0.60 | 0.40 |
| ('GP', 'random') | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 6.00 | 0.65 | 0.00 | 0.32 | 0.33 | 0.33 | 0.67 | 0.47 |
| current | 10.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 10.00 | 0.40 | 1.00 | 0.14 | 0.40 | 0.80 | 0.60 | 0.95 |
| insight_generic | 10.00 | 0.74 | 0.00 | 0.25 | 0.20 | 0.52 | 0.60 | 0.52 |
| insight_global | 10.00 | 0.29 | 0.50 | 0.25 | 0.80 | 0.52 | 0.90 | 0.52 |
| predicate_relax | 10.00 | 0.73 | 0.00 | 0.04 | 0.20 | 0.21 | 0.50 | 0.93 |
| random | 10.00 | 1.00 | 0.00 | 0.70 | 0.00 | 0.70 | 0.00 | 0.89 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.50 | 0.30 | 0.20 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.38 | 0.38 | 0.24 |
| insight_generic | 0.12 | 0.14 | 0.74 |
| insight_global | 0.18 | 0.62 | 0.20 |
| predicate_relax | 0.12 | 0.02 | 0.85 |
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
    GP   NaN       450    0.087      0.151

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

