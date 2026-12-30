# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=112 sessions; best trajectory goal_recog 0.59 vs best reference insight_global 0.11 (gap +0.48, p=8.74e-13); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.05 |
| goal_recog | 0.62 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.12 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.80 |
| current | 0.13 |
| goal_recog | 0.67 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.20 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.55 |
| current | 0.47 |
| goal_recog | 0.68 |
| insight_generic | 0.22 |
| insight_global | 0.32 |
| predicate_relax | 0.47 |
| random | 0.36 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.37 | 0.36 | 0.36 | 0.66 |
| ('GP', 'current') | 0.10 | 0.07 | 0.05 | 0.05 | 0.10 |
| ('GP', 'goal_recog') | 0.58 | 0.60 | 0.59 | 0.59 | 0.66 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.13 | 0.13 | 0.12 | 0.12 | 0.16 |
| ('GP', 'random') | 0.01 | 0.03 | 0.03 | 0.02 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 622.00 | 0.20 | 0.87 | 0.24 | 0.85 | 0.52 | 0.58 | 0.97 |
| current | 634.00 | 0.85 | 0.15 | 1.00 | 0.10 | 1.00 | 0.09 | 1.00 |
| goal_recog | 1265.00 | 0.33 | 0.77 | 0.06 | 0.67 | 0.26 | 0.56 | 1.00 |
| insight_generic | 1265.00 | 0.93 | 0.06 | 0.33 | 0.09 | 0.51 | 0.08 | 1.00 |
| insight_global | 1265.00 | 0.90 | 0.06 | 0.33 | 0.14 | 0.51 | 0.13 | 1.00 |
| predicate_relax | 634.00 | 0.80 | 0.21 | 0.23 | 0.20 | 0.51 | 0.18 | 0.99 |
| random | 1265.00 | 0.99 | 0.00 | 0.95 | 0.01 | 0.95 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.27 | 0.34 | 0.39 |
| current | 0.09 | 0.00 | 0.91 |
| goal_recog | 0.25 | 0.28 | 0.47 |
| insight_generic | 0.01 | 0.38 | 0.61 |
| insight_global | 0.03 | 0.91 | 0.06 |
| predicate_relax | 0.10 | 0.12 | 0.79 |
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
    GP   NaN       290    0.476      0.584

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

