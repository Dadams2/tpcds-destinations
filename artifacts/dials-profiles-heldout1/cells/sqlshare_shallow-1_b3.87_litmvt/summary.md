# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory attention_belief 0.75 vs best reference current 0.14 (gap +0.61, p=0.00781); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.91 |
| current | 0.18 |
| goal_recog | 0.91 |
| insight_generic | 0.09 |
| insight_global | 0.09 |
| predicate_relax | 0.18 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| current | 0.14 |
| goal_recog | 0.86 |
| insight_generic | 0.10 |
| insight_global | 0.10 |
| predicate_relax | 0.14 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| current | 0.55 |
| goal_recog | 0.69 |
| insight_generic | 0.25 |
| insight_global | 0.37 |
| predicate_relax | 0.62 |
| random | 0.49 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.81 | 0.81 | 0.86 | 0.91 | 0.86 |
| ('GP', 'current') | 0.10 | 0.10 | 0.14 | 0.14 | 0.14 |
| ('GP', 'goal_recog') | 0.81 | 0.81 | 0.86 | 0.91 | 0.86 |
| ('GP', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.14 | 0.14 | 0.14 |
| ('GP', 'random') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 19.00 | 0.16 | 0.80 | 0.33 | 0.80 | 0.43 | 0.68 | 0.94 |
| current | 19.00 | 0.90 | 0.20 | 1.00 | 0.10 | 1.00 | 0.16 | 1.00 |
| goal_recog | 19.00 | 0.39 | 0.60 | 0.45 | 0.40 | 0.52 | 0.68 | 1.00 |
| insight_generic | 19.00 | 0.68 | 0.40 | 0.46 | 0.20 | 0.58 | 0.10 | 1.00 |
| insight_global | 19.00 | 0.68 | 0.40 | 0.46 | 0.20 | 0.58 | 0.10 | 1.00 |
| predicate_relax | 19.00 | 0.86 | 0.20 | 1.00 | 0.10 | 1.00 | 0.16 | 1.00 |
| random | 19.00 | 1.00 | 0.00 | 0.86 | 0.00 | 0.86 | 0.00 | 0.96 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.40 | 0.16 | 0.44 |
| current | 0.16 | 0.00 | 0.84 |
| goal_recog | 0.38 | 0.12 | 0.51 |
| insight_generic | 0.02 | 0.30 | 0.67 |
| insight_global | 0.02 | 0.87 | 0.10 |
| predicate_relax | 0.17 | 0.00 | 0.83 |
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
    GP   NaN       290    0.138      0.467

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

