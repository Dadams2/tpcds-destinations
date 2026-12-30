# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=57 sessions; best trajectory goal_recog 0.26 vs best reference insight_global 0.07 (gap +0.19, p=0.000394); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.09 |
| current | 0.00 |
| goal_recog | 0.19 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.09 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.07 |
| current | 0.03 |
| goal_recog | 0.15 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.12 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.34 |
| goal_recog | 0.39 |
| insight_generic | 0.26 |
| insight_global | 0.28 |
| predicate_relax | 0.31 |
| random | 0.25 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.17 | 0.14 | 0.12 | 0.09 | 0.05 |
| ('GP', 'current') | 0.03 | 0.05 | 0.07 | 0.07 | 0.03 |
| ('GP', 'goal_recog') | 0.34 | 0.29 | 0.25 | 0.22 | 0.15 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.03 | 0.05 | 0.10 | 0.14 | 0.12 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 227.00 | 0.73 | 0.25 | 0.11 | 0.18 | 0.27 | 0.14 | 0.89 |
| current | 230.00 | 0.94 | 0.07 | 1.00 | 0.05 | 1.00 | 0.05 | 1.00 |
| goal_recog | 467.00 | 0.78 | 0.29 | 0.19 | 0.20 | 0.54 | 0.22 | 1.00 |
| insight_generic | 467.00 | 0.96 | 0.00 | 0.30 | 0.07 | 0.60 | 0.04 | 1.00 |
| insight_global | 467.00 | 0.96 | 0.00 | 0.30 | 0.07 | 0.60 | 0.06 | 1.00 |
| predicate_relax | 230.00 | 0.94 | 0.05 | 0.31 | 0.05 | 0.56 | 0.08 | 1.00 |
| random | 467.00 | 0.99 | 0.02 | 0.85 | 0.01 | 0.85 | 0.00 | 0.99 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.52 | 0.42 |
| current | 0.05 | 0.04 | 0.92 |
| goal_recog | 0.08 | 0.53 | 0.40 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.01 | 0.85 | 0.14 |
| predicate_relax | 0.03 | 0.23 | 0.74 |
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
    GP   NaN       161    0.366      0.253

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

