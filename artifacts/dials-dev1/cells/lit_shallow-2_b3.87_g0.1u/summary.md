# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=41 sessions; best trajectory goal_recog 0.23 vs best reference insight_global 0.05 (gap +0.18, p=0.0085); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.10 |
| current | 0.00 |
| goal_recog | 0.27 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.04 |
| goal_recog | 0.38 |
| insight_generic | 0.02 |
| insight_global | 0.04 |
| predicate_relax | 0.09 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.30 |
| goal_recog | 0.45 |
| insight_generic | 0.25 |
| insight_global | 0.27 |
| predicate_relax | 0.32 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.09 | 0.16 | 0.20 | 0.24 | 0.29 |
| ('GP', 'current') | 0.02 | 0.02 | 0.02 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.18 | 0.27 | 0.33 | 0.33 | 0.38 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.04 | 0.02 | 0.02 | 0.09 | 0.09 |
| ('GP', 'random') | 0.02 | 0.00 | 0.02 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 169.00 | 0.66 | 0.24 | 0.31 | 0.37 | 0.38 | 0.21 | 1.00 |
| current | 179.00 | 0.99 | 0.00 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 434.00 | 0.70 | 0.30 | 0.35 | 0.22 | 0.65 | 0.20 | 0.99 |
| insight_generic | 434.00 | 0.99 | 0.00 | 0.17 | 0.00 | 0.30 | 0.04 | 1.00 |
| insight_global | 434.00 | 0.98 | 0.00 | 0.17 | 0.00 | 0.30 | 0.04 | 1.00 |
| predicate_relax | 179.00 | 0.96 | 0.04 | 0.15 | 0.06 | 0.36 | 0.06 | 1.00 |
| random | 434.00 | 0.99 | 0.02 | 0.88 | 0.01 | 0.88 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.09 | 0.45 | 0.47 |
| current | 0.01 | 0.06 | 0.93 |
| goal_recog | 0.08 | 0.36 | 0.56 |
| insight_generic | 0.01 | 0.51 | 0.48 |
| insight_global | 0.01 | 0.84 | 0.15 |
| predicate_relax | 0.01 | 0.16 | 0.82 |
| random | 0.00 | 0.03 | 0.97 |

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
    GP   NaN       161     0.28      0.422

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

