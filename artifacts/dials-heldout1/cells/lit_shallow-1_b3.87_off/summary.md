# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=129 sessions; best trajectory attention_belief 0.44 vs best reference insight_global 0.13 (gap +0.30, p=1.07e-07); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.09 |
| goal_recog | 0.29 |
| insight_generic | 0.08 |
| insight_global | 0.13 |
| predicate_relax | 0.19 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.79 |
| current | 0.10 |
| goal_recog | 0.46 |
| insight_generic | 0.07 |
| insight_global | 0.12 |
| predicate_relax | 0.22 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.39 |
| goal_recog | 0.44 |
| insight_generic | 0.29 |
| insight_global | 0.37 |
| predicate_relax | 0.45 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.49 | 0.52 | 0.55 | 0.56 | 0.77 |
| ('GP', 'current') | 0.08 | 0.08 | 0.09 | 0.11 | 0.10 |
| ('GP', 'goal_recog') | 0.29 | 0.33 | 0.39 | 0.38 | 0.46 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('GP', 'predicate_relax') | 0.12 | 0.14 | 0.19 | 0.19 | 0.22 |
| ('GP', 'random') | 0.05 | 0.03 | 0.04 | 0.04 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 681.00 | 0.38 | 0.71 | 0.17 | 0.59 | 0.45 | 0.49 | 1.00 |
| current | 699.00 | 0.87 | 0.15 | 1.00 | 0.14 | 1.00 | 0.11 | 1.00 |
| goal_recog | 830.00 | 0.78 | 0.19 | 0.45 | 0.22 | 0.75 | 0.23 | 1.00 |
| insight_generic | 830.00 | 0.96 | 0.07 | 0.39 | 0.06 | 0.59 | 0.05 | 1.00 |
| insight_global | 830.00 | 0.93 | 0.12 | 0.39 | 0.09 | 0.59 | 0.10 | 1.00 |
| predicate_relax | 699.00 | 0.73 | 0.26 | 0.20 | 0.23 | 0.46 | 0.18 | 1.00 |
| random | 830.00 | 0.96 | 0.03 | 0.79 | 0.03 | 0.79 | 0.04 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.38 | 0.35 |
| current | 0.11 | 0.03 | 0.86 |
| goal_recog | 0.12 | 0.34 | 0.54 |
| insight_generic | 0.01 | 0.32 | 0.67 |
| insight_global | 0.02 | 0.65 | 0.33 |
| predicate_relax | 0.09 | 0.11 | 0.80 |
| random | 0.01 | 0.05 | 0.94 |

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
    GP   NaN       321    0.611      0.593

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

