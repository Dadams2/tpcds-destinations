# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=8 sessions; best trajectory goal_recog 0.47 vs best reference current 0.00 (gap +0.47, p=0.0312); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.00 |
| goal_recog | 0.50 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.08 |
| goal_recog | 0.58 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.08 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.46 |
| goal_recog | 0.66 |
| insight_generic | 0.25 |
| insight_global | 0.29 |
| predicate_relax | 0.46 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.75 | 0.58 | 0.58 | 0.75 | 0.58 |
| ('GP', 'current') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'goal_recog') | 0.67 | 0.58 | 0.67 | 0.67 | 0.58 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.08 | 0.17 | 0.08 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 46.00 | 0.77 | 0.08 | 0.28 | 0.22 | 0.36 | 0.33 | 0.96 |
| current | 46.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 69.00 | 0.62 | 0.47 | 0.33 | 0.27 | 0.55 | 0.25 | 0.97 |
| insight_generic | 69.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.68 | 0.00 | 1.00 |
| insight_global | 69.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.68 | 0.00 | 0.81 |
| predicate_relax | 46.00 | 0.90 | 0.08 | 0.17 | 0.04 | 0.49 | 0.02 | 1.00 |
| random | 69.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.40 | 0.44 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.13 | 0.30 | 0.57 |
| insight_generic | 0.00 | 0.40 | 0.60 |
| insight_global | 0.00 | 0.73 | 0.27 |
| predicate_relax | 0.03 | 0.15 | 0.82 |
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
    GP   NaN       290    0.083       0.29

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

