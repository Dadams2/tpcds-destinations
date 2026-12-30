# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=64 sessions; best trajectory goal_recog 0.21 vs best reference insight_global 0.05 (gap +0.16, p=0.000601); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.05 |
| goal_recog | 0.28 |
| insight_generic | 0.00 |
| insight_global | 0.05 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.09 |
| goal_recog | 0.59 |
| insight_generic | 0.00 |
| insight_global | 0.04 |
| predicate_relax | 0.16 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.40 |
| goal_recog | 0.53 |
| insight_generic | 0.22 |
| insight_global | 0.26 |
| predicate_relax | 0.40 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.09 | 0.13 | 0.20 | 0.33 | 0.55 |
| ('GP', 'current') | 0.04 | 0.01 | 0.03 | 0.04 | 0.10 |
| ('GP', 'goal_recog') | 0.12 | 0.17 | 0.26 | 0.41 | 0.54 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.06 | 0.01 | 0.03 | 0.09 | 0.14 |
| ('GP', 'random') | 0.00 | 0.03 | 0.03 | 0.01 | 0.01 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 208.00 | 0.48 | 0.54 | 0.27 | 0.60 | 0.39 | 0.39 | 1.00 |
| current | 209.00 | 0.95 | 0.00 | 1.00 | 0.07 | 1.00 | 0.07 | 1.00 |
| goal_recog | 535.00 | 0.66 | 0.35 | 0.54 | 0.33 | 0.77 | 0.21 | 1.00 |
| insight_generic | 535.00 | 1.00 | 0.00 | 0.36 | 0.00 | 0.50 | 0.00 | 1.00 |
| insight_global | 535.00 | 0.96 | 0.00 | 0.36 | 0.08 | 0.50 | 0.07 | 1.00 |
| predicate_relax | 209.00 | 0.91 | 0.10 | 0.20 | 0.07 | 0.47 | 0.10 | 1.00 |
| random | 535.00 | 0.99 | 0.01 | 0.87 | 0.01 | 0.87 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.42 | 0.41 |
| current | 0.07 | 0.10 | 0.84 |
| goal_recog | 0.11 | 0.35 | 0.55 |
| insight_generic | 0.00 | 0.45 | 0.55 |
| insight_global | 0.01 | 0.83 | 0.16 |
| predicate_relax | 0.04 | 0.15 | 0.81 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       161    0.429      0.658

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

