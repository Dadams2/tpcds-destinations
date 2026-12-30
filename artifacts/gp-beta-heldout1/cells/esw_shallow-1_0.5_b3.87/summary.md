# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=157 sessions; best trajectory goal_recog 0.60 vs best reference insight_global 0.07 (gap +0.53, p=1.12e-20); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.08 |
| goal_recog | 0.64 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.12 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.72 |
| current | 0.13 |
| goal_recog | 0.64 |
| insight_generic | 0.06 |
| insight_global | 0.08 |
| predicate_relax | 0.35 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.52 |
| current | 0.45 |
| goal_recog | 0.72 |
| insight_generic | 0.24 |
| insight_global | 0.29 |
| predicate_relax | 0.45 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.35 | 0.35 | 0.31 | 0.30 | 0.50 |
| ('GP', 'current') | 0.07 | 0.07 | 0.05 | 0.06 | 0.12 |
| ('GP', 'goal_recog') | 0.58 | 0.57 | 0.56 | 0.61 | 0.64 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.09 | 0.14 | 0.07 | 0.12 | 0.23 |
| ('GP', 'random') | 0.04 | 0.01 | 0.04 | 0.03 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1466.00 | 0.21 | 0.87 | 0.18 | 0.82 | 0.33 | 0.59 | 1.00 |
| current | 1508.00 | 0.89 | 0.10 | 1.00 | 0.09 | 1.00 | 0.09 | 1.00 |
| goal_recog | 3184.00 | 0.19 | 0.94 | 0.16 | 0.82 | 0.53 | 0.64 | 1.00 |
| insight_generic | 3184.00 | 0.95 | 0.00 | 0.31 | 0.08 | 0.61 | 0.05 | 1.00 |
| insight_global | 3184.00 | 0.95 | 0.00 | 0.31 | 0.08 | 0.61 | 0.07 | 1.00 |
| predicate_relax | 1508.00 | 0.76 | 0.24 | 0.21 | 0.25 | 0.44 | 0.20 | 1.00 |
| random | 3184.00 | 0.98 | 0.02 | 0.91 | 0.02 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.26 | 0.31 | 0.43 |
| current | 0.09 | 0.01 | 0.91 |
| goal_recog | 0.32 | 0.30 | 0.38 |
| insight_generic | 0.01 | 0.43 | 0.56 |
| insight_global | 0.02 | 0.82 | 0.15 |
| predicate_relax | 0.10 | 0.08 | 0.81 |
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
    GP   NaN       294    0.578       0.53

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

