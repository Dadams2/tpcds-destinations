# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.34 vs best reference current 0.05 (gap +0.29, p=0.0312); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.18 |
| current | 0.00 |
| goal_recog | 0.36 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.08 |
| goal_recog | 0.54 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.15 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.39 |
| goal_recog | 0.68 |
| insight_generic | 0.22 |
| insight_global | 0.25 |
| predicate_relax | 0.39 |
| random | 0.30 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.15 | 0.15 | 0.39 | 0.46 | 0.54 |
| ('GP', 'current') | 0.00 | 0.00 | 0.08 | 0.00 | 0.08 |
| ('GP', 'goal_recog') | 0.23 | 0.15 | 0.54 | 0.61 | 0.54 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.08 | 0.08 | 0.08 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 53.00 | 0.40 | 0.54 | 0.12 | 0.69 | 0.16 | 0.51 | 0.87 |
| current | 53.00 | 0.98 | 0.00 | 1.00 | 0.00 | 1.00 | 0.06 | 1.00 |
| goal_recog | 89.00 | 0.38 | 0.68 | 0.31 | 0.55 | 0.43 | 0.44 | 0.97 |
| insight_generic | 89.00 | 1.00 | 0.00 | 0.19 | 0.00 | 0.55 | 0.00 | 1.00 |
| insight_global | 89.00 | 1.00 | 0.00 | 0.19 | 0.00 | 0.55 | 0.00 | 0.88 |
| predicate_relax | 53.00 | 0.82 | 0.23 | 0.23 | 0.12 | 1.00 | 0.11 | 1.00 |
| random | 89.00 | 0.99 | 0.00 | 0.94 | 0.02 | 0.94 | 0.02 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.23 | 0.53 |
| current | 0.06 | 0.00 | 0.94 |
| goal_recog | 0.20 | 0.14 | 0.66 |
| insight_generic | 0.00 | 0.55 | 0.45 |
| insight_global | 0.00 | 0.88 | 0.12 |
| predicate_relax | 0.11 | 0.00 | 0.89 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       294    0.044      0.637

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

