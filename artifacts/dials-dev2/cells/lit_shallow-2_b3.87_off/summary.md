# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=54 sessions; best trajectory goal_recog 0.32 vs best reference insight_global 0.07 (gap +0.24, p=0.000713); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.28 |
| current | 0.02 |
| goal_recog | 0.41 |
| insight_generic | 0.02 |
| insight_global | 0.07 |
| predicate_relax | 0.15 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.07 |
| goal_recog | 0.65 |
| insight_generic | 0.01 |
| insight_global | 0.06 |
| predicate_relax | 0.18 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.46 |
| goal_recog | 0.56 |
| insight_generic | 0.24 |
| insight_global | 0.27 |
| predicate_relax | 0.48 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.31 | 0.31 | 0.34 | 0.53 | 0.62 |
| ('GP', 'current') | 0.06 | 0.04 | 0.04 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.31 | 0.35 | 0.43 | 0.54 | 0.63 |
| ('GP', 'insight_generic') | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.09 | 0.06 | 0.09 | 0.15 | 0.19 |
| ('GP', 'random') | 0.00 | 0.00 | 0.01 | 0.01 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 236.00 | 0.35 | 0.75 | 0.15 | 0.61 | 0.31 | 0.43 | 0.99 |
| current | 236.00 | 0.95 | 0.00 | 1.00 | 0.08 | 1.00 | 0.06 | 1.00 |
| goal_recog | 430.00 | 0.44 | 0.69 | 0.27 | 0.47 | 0.61 | 0.33 | 1.00 |
| insight_generic | 430.00 | 0.99 | 0.00 | 0.30 | 0.00 | 0.52 | 0.03 | 1.00 |
| insight_global | 430.00 | 0.96 | 0.00 | 0.30 | 0.05 | 0.52 | 0.07 | 1.00 |
| predicate_relax | 236.00 | 0.77 | 0.24 | 0.20 | 0.18 | 0.45 | 0.18 | 1.00 |
| random | 430.00 | 0.99 | 0.01 | 0.85 | 0.01 | 0.85 | 0.01 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.35 | 0.47 |
| current | 0.06 | 0.01 | 0.93 |
| goal_recog | 0.14 | 0.35 | 0.50 |
| insight_generic | 0.01 | 0.46 | 0.54 |
| insight_global | 0.01 | 0.74 | 0.24 |
| predicate_relax | 0.07 | 0.10 | 0.83 |
| random | 0.00 | 0.02 | 0.97 |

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
    GP   NaN       161    0.422      0.661

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

