# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=38 sessions; best trajectory attention_belief 0.28 vs best reference insight_global 0.13 (gap +0.15, p=0.0475); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.18 |
| current | 0.00 |
| goal_recog | 0.13 |
| insight_generic | 0.08 |
| insight_global | 0.13 |
| predicate_relax | 0.05 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.07 |
| goal_recog | 0.20 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.09 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.29 |
| goal_recog | 0.32 |
| insight_generic | 0.35 |
| insight_global | 0.44 |
| predicate_relax | 0.31 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.50 | 0.46 | 0.34 | 0.29 | 0.39 |
| ('GP', 'current') | 0.04 | 0.02 | 0.00 | 0.02 | 0.07 |
| ('GP', 'goal_recog') | 0.36 | 0.20 | 0.29 | 0.18 | 0.20 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.09 | 0.07 | 0.07 | 0.07 | 0.09 |
| ('GP', 'random') | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 208.00 | 0.65 | 0.42 | 0.30 | 0.38 | 0.56 | 0.24 | 0.99 |
| current | 210.00 | 0.97 | 0.00 | 1.00 | 0.01 | 1.00 | 0.06 | 1.00 |
| goal_recog | 272.00 | 0.95 | 0.00 | 0.32 | 0.04 | 0.71 | 0.13 | 1.00 |
| insight_generic | 272.00 | 0.97 | 0.00 | 0.39 | 0.06 | 0.69 | 0.03 | 1.00 |
| insight_global | 272.00 | 0.96 | 0.00 | 0.39 | 0.06 | 0.69 | 0.06 | 1.00 |
| predicate_relax | 210.00 | 0.94 | 0.04 | 0.20 | 0.05 | 0.49 | 0.06 | 1.00 |
| random | 272.00 | 1.00 | 0.00 | 0.79 | 0.00 | 0.79 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.54 | 0.34 |
| current | 0.06 | 0.07 | 0.88 |
| goal_recog | 0.05 | 0.39 | 0.56 |
| insight_generic | 0.01 | 0.40 | 0.59 |
| insight_global | 0.01 | 0.74 | 0.25 |
| predicate_relax | 0.03 | 0.17 | 0.81 |
| random | 0.00 | 0.08 | 0.92 |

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
    GP   NaN       321    0.296      0.323

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

