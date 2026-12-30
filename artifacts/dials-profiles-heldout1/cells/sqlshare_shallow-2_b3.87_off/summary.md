# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=16 sessions; best trajectory goal_recog 0.29 vs best reference random 0.02 (gap +0.27, p=0.00391); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.00 |
| goal_recog | 0.38 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.06 |
| random | 0.12 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.65 |
| current | 0.06 |
| goal_recog | 0.59 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.18 |
| random | 0.06 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.56 |
| current | 0.44 |
| goal_recog | 0.56 |
| insight_generic | 0.19 |
| insight_global | 0.20 |
| predicate_relax | 0.52 |
| random | 0.46 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.18 | 0.29 | 0.35 | 0.29 | 0.65 |
| ('GP', 'current') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.18 | 0.23 | 0.35 | 0.35 | 0.59 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.06 | 0.06 | 0.12 | 0.06 | 0.18 |
| ('GP', 'random') | 0.00 | 0.00 | 0.06 | 0.06 | 0.06 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 83.00 | 0.27 | 0.76 | 0.30 | 0.81 | 0.32 | 0.46 | 0.96 |
| current | 83.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 127.00 | 0.58 | 0.44 | 0.42 | 0.45 | 0.49 | 0.32 | 0.98 |
| insight_generic | 127.00 | 1.00 | 0.00 | 0.60 | 0.00 | 0.68 | 0.00 | 1.00 |
| insight_global | 127.00 | 1.00 | 0.00 | 0.60 | 0.00 | 0.68 | 0.00 | 1.00 |
| predicate_relax | 83.00 | 0.92 | 0.10 | 1.00 | 0.05 | 1.00 | 0.02 | 1.00 |
| random | 127.00 | 0.95 | 0.09 | 0.94 | 0.05 | 0.94 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.22 | 0.20 | 0.58 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.19 | 0.12 | 0.70 |
| insight_generic | 0.00 | 0.38 | 0.62 |
| insight_global | 0.00 | 0.85 | 0.15 |
| predicate_relax | 0.02 | 0.12 | 0.86 |
| random | 0.01 | 0.01 | 0.98 |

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
    GP   NaN       290    0.059      0.647

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

