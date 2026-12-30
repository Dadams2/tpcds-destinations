# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=221 sessions; best trajectory goal_recog 0.31 vs best reference insight_global 0.07 (gap +0.24, p=8.86e-15); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.04 |
| goal_recog | 0.34 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.15 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.09 |
| goal_recog | 0.53 |
| insight_generic | 0.04 |
| insight_global | 0.08 |
| predicate_relax | 0.22 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.46 |
| current | 0.42 |
| goal_recog | 0.55 |
| insight_generic | 0.25 |
| insight_global | 0.33 |
| predicate_relax | 0.46 |
| random | 0.34 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.20 | 0.22 | 0.27 | 0.26 | 0.50 |
| ('GP', 'current') | 0.04 | 0.04 | 0.05 | 0.06 | 0.09 |
| ('GP', 'goal_recog') | 0.25 | 0.31 | 0.38 | 0.38 | 0.51 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.04 | 0.07 | 0.10 | 0.10 | 0.20 |
| ('GP', 'random') | 0.03 | 0.02 | 0.02 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1474.00 | 0.54 | 0.46 | 0.08 | 0.47 | 0.21 | 0.35 | 1.00 |
| current | 1522.00 | 0.96 | 0.05 | 1.00 | 0.04 | 1.00 | 0.03 | 1.00 |
| goal_recog | 2401.00 | 0.52 | 0.56 | 0.08 | 0.44 | 0.31 | 0.33 | 1.00 |
| insight_generic | 2401.00 | 0.98 | 0.00 | 0.33 | 0.04 | 0.51 | 0.03 | 1.00 |
| insight_global | 2401.00 | 0.95 | 0.00 | 0.33 | 0.05 | 0.51 | 0.07 | 1.00 |
| predicate_relax | 1522.00 | 0.82 | 0.16 | 0.16 | 0.16 | 0.48 | 0.14 | 1.00 |
| random | 2401.00 | 0.99 | 0.01 | 0.95 | 0.01 | 0.95 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.13 | 0.44 | 0.43 |
| current | 0.03 | 0.08 | 0.89 |
| goal_recog | 0.13 | 0.38 | 0.49 |
| insight_generic | 0.01 | 0.29 | 0.70 |
| insight_global | 0.01 | 0.61 | 0.37 |
| predicate_relax | 0.06 | 0.14 | 0.80 |
| random | 0.00 | 0.05 | 0.95 |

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
    GP   NaN       321    0.723      0.646

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

