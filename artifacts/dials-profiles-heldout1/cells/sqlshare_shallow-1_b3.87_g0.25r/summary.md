# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory attention_belief 0.58 vs best reference random 0.02 (gap +0.56, p=0.00195); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.09 |
| goal_recog | 0.45 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.09 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.07 |
| goal_recog | 0.60 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.13 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.63 |
| current | 0.53 |
| goal_recog | 0.63 |
| insight_generic | 0.22 |
| insight_global | 0.21 |
| predicate_relax | 0.55 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.80 | 0.67 | 0.67 | 0.67 | 0.53 |
| ('GP', 'current') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.73 | 0.67 | 0.73 | 0.60 | 0.60 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.07 | 0.07 | 0.07 | 0.13 | 0.13 |
| ('GP', 'random') | 0.07 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 62.00 | 0.59 | 0.31 | 0.29 | 0.48 | 0.43 | 0.48 | 0.96 |
| current | 62.00 | 0.97 | 0.00 | 1.00 | 0.07 | 1.00 | 0.03 | 1.00 |
| goal_recog | 82.00 | 0.62 | 0.40 | 0.32 | 0.22 | 0.55 | 0.37 | 0.97 |
| insight_generic | 82.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.68 | 0.00 | 1.00 |
| insight_global | 82.00 | 1.00 | 0.00 | 0.47 | 0.00 | 0.68 | 0.00 | 1.00 |
| predicate_relax | 62.00 | 0.90 | 0.06 | 0.17 | 0.10 | 0.49 | 0.05 | 1.00 |
| random | 82.00 | 0.99 | 0.00 | 0.85 | 0.00 | 0.85 | 0.01 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.37 | 0.35 |
| current | 0.03 | 0.00 | 0.97 |
| goal_recog | 0.17 | 0.31 | 0.52 |
| insight_generic | 0.00 | 0.37 | 0.63 |
| insight_global | 0.00 | 0.73 | 0.27 |
| predicate_relax | 0.04 | 0.07 | 0.89 |
| random | 0.00 | 0.06 | 0.94 |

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
    GP   NaN       290    0.093      0.319

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

