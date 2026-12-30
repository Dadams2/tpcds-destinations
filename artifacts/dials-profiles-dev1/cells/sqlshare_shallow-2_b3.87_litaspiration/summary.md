# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=74 sessions; best trajectory goal_recog 0.26 vs best reference insight_global 0.08 (gap +0.18, p=0.000368); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.24 |
| current | 0.01 |
| goal_recog | 0.38 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.15 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.51 |
| current | 0.04 |
| goal_recog | 0.47 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.23 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.53 |
| current | 0.48 |
| goal_recog | 0.66 |
| insight_generic | 0.27 |
| insight_global | 0.29 |
| predicate_relax | 0.53 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.18 | 0.18 | 0.17 | 0.27 | 0.43 |
| ('GP', 'current') | 0.01 | 0.01 | 0.01 | 0.05 | 0.04 |
| ('GP', 'goal_recog') | 0.17 | 0.25 | 0.31 | 0.39 | 0.46 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('GP', 'predicate_relax') | 0.03 | 0.07 | 0.07 | 0.08 | 0.20 |
| ('GP', 'random') | 0.00 | 0.03 | 0.03 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 470.00 | 0.42 | 0.67 | 0.08 | 0.59 | 0.21 | 0.34 | 0.97 |
| current | 472.00 | 0.97 | 0.00 | 1.00 | 0.04 | 1.00 | 0.03 | 1.00 |
| goal_recog | 1181.00 | 0.61 | 0.56 | 0.11 | 0.39 | 0.35 | 0.24 | 1.00 |
| insight_generic | 1181.00 | 0.96 | 0.05 | 0.30 | 0.04 | 0.61 | 0.04 | 1.00 |
| insight_global | 1181.00 | 0.96 | 0.05 | 0.30 | 0.04 | 0.61 | 0.07 | 1.00 |
| predicate_relax | 472.00 | 0.70 | 0.36 | 0.24 | 0.32 | 1.00 | 0.18 | 1.00 |
| random | 1181.00 | 0.99 | 0.00 | 0.98 | 0.01 | 0.98 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.27 | 0.53 |
| current | 0.03 | 0.02 | 0.95 |
| goal_recog | 0.12 | 0.29 | 0.60 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.02 | 0.80 | 0.19 |
| predicate_relax | 0.13 | 0.05 | 0.81 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       313    0.246      0.621

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

