# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=25 sessions; best trajectory goal_recog 0.23 vs best reference random 0.02 (gap +0.21, p=0.00314); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.04 |
| goal_recog | 0.40 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.04 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.64 |
| current | 0.08 |
| goal_recog | 0.48 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.12 |
| random | 0.08 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.39 |
| goal_recog | 0.57 |
| insight_generic | 0.23 |
| insight_global | 0.21 |
| predicate_relax | 0.37 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.08 | 0.12 | 0.12 | 0.16 | 0.44 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.04 |
| ('GP', 'goal_recog') | 0.08 | 0.12 | 0.24 | 0.36 | 0.36 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.04 | 0.00 | 0.00 | 0.00 |
| ('GP', 'random') | 0.00 | 0.04 | 0.08 | 0.00 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 239.00 | 0.58 | 0.38 | 0.24 | 0.47 | 0.33 | 0.26 | 0.98 |
| current | 244.00 | 0.99 | 0.02 | 1.00 | 0.01 | 1.00 | 0.00 | 1.00 |
| goal_recog | 607.00 | 0.54 | 0.53 | 0.38 | 0.35 | 0.68 | 0.25 | 1.00 |
| insight_generic | 607.00 | 1.00 | 0.00 | 0.38 | 0.00 | 0.72 | 0.00 | 1.00 |
| insight_global | 607.00 | 1.00 | 0.00 | 0.38 | 0.00 | 0.72 | 0.00 | 1.00 |
| predicate_relax | 244.00 | 0.95 | 0.03 | 0.19 | 0.06 | 0.48 | 0.05 | 1.00 |
| random | 607.00 | 0.98 | 0.03 | 0.93 | 0.01 | 0.93 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.10 | 0.34 | 0.56 |
| current | 0.00 | 0.01 | 0.99 |
| goal_recog | 0.12 | 0.31 | 0.56 |
| insight_generic | 0.00 | 0.21 | 0.79 |
| insight_global | 0.00 | 0.81 | 0.19 |
| predicate_relax | 0.02 | 0.07 | 0.91 |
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
    GP   NaN       450    0.056      0.286

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

