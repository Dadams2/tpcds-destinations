# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=54 sessions; best trajectory attention_belief 0.33 vs best reference insight_global 0.11 (gap +0.22, p=0.000134); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.06 |
| goal_recog | 0.15 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.11 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.06 |
| goal_recog | 0.19 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.16 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.30 |
| goal_recog | 0.32 |
| insight_generic | 0.29 |
| insight_global | 0.32 |
| predicate_relax | 0.33 |
| random | 0.26 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.48 | 0.37 | 0.37 | 0.39 |
| ('GP', 'current') | 0.11 | 0.10 | 0.05 | 0.10 | 0.07 |
| ('GP', 'goal_recog') | 0.29 | 0.29 | 0.29 | 0.21 | 0.19 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.08 | 0.05 | 0.08 | 0.11 | 0.16 |
| ('GP', 'random') | 0.00 | 0.00 | 0.03 | 0.02 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 366.00 | 0.59 | 0.51 | 0.14 | 0.37 | 0.29 | 0.35 | 1.00 |
| current | 379.00 | 0.91 | 0.07 | 1.00 | 0.09 | 1.00 | 0.10 | 1.00 |
| goal_recog | 482.00 | 0.77 | 0.23 | 0.37 | 0.19 | 0.70 | 0.20 | 1.00 |
| insight_generic | 482.00 | 0.94 | 0.04 | 0.30 | 0.04 | 0.52 | 0.05 | 1.00 |
| insight_global | 482.00 | 0.93 | 0.04 | 0.30 | 0.05 | 0.52 | 0.09 | 1.00 |
| predicate_relax | 379.00 | 0.89 | 0.12 | 0.23 | 0.08 | 0.52 | 0.11 | 1.00 |
| random | 482.00 | 0.99 | 0.01 | 0.79 | 0.00 | 0.79 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.16 | 0.44 | 0.41 |
| current | 0.10 | 0.03 | 0.87 |
| goal_recog | 0.10 | 0.38 | 0.52 |
| insight_generic | 0.01 | 0.46 | 0.53 |
| insight_global | 0.03 | 0.80 | 0.18 |
| predicate_relax | 0.04 | 0.15 | 0.81 |
| random | 0.00 | 0.03 | 0.96 |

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
    GP   NaN       161    0.466      0.377

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

