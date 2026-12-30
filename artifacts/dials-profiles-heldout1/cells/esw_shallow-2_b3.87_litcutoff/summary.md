# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=276 sessions; best trajectory goal_recog 0.58 vs best reference insight_global 0.11 (gap +0.47, p=5.93e-32); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.37 |
| current | 0.05 |
| goal_recog | 0.83 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.13 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.70 |
| current | 0.08 |
| goal_recog | 0.86 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.22 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.54 |
| current | 0.46 |
| goal_recog | 0.89 |
| insight_generic | 0.22 |
| insight_global | 0.31 |
| predicate_relax | 0.47 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.10 | 0.18 | 0.23 | 0.22 | 0.35 |
| ('GP', 'current') | 0.01 | 0.01 | 0.01 | 0.02 | 0.04 |
| ('GP', 'goal_recog') | 0.23 | 0.45 | 0.65 | 0.76 | 0.84 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.03 | 0.06 | 0.05 | 0.07 | 0.10 |
| ('GP', 'random') | 0.02 | 0.01 | 0.00 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 5099.00 | 0.28 | 0.83 | 0.10 | 0.75 | 0.32 | 0.50 | 1.00 |
| current | 5260.00 | 0.93 | 0.07 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| goal_recog | 12238.00 | 0.09 | 0.99 | 0.06 | 0.96 | 0.36 | 0.68 | 1.00 |
| insight_generic | 12238.00 | 0.94 | 0.03 | 0.28 | 0.07 | 0.44 | 0.08 | 1.00 |
| insight_global | 12238.00 | 0.91 | 0.07 | 0.28 | 0.11 | 0.44 | 0.11 | 1.00 |
| predicate_relax | 5260.00 | 0.80 | 0.19 | 0.21 | 0.21 | 0.46 | 0.16 | 1.00 |
| random | 12238.00 | 0.99 | 0.01 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.20 | 0.36 | 0.43 |
| current | 0.06 | 0.01 | 0.93 |
| goal_recog | 0.34 | 0.32 | 0.34 |
| insight_generic | 0.02 | 0.41 | 0.57 |
| insight_global | 0.02 | 0.89 | 0.09 |
| predicate_relax | 0.08 | 0.09 | 0.83 |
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
    GP   NaN       290    0.952      0.573

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

