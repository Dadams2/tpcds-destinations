# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=20 sessions; best trajectory goal_recog 0.46 vs best reference insight_generic 0.05 (gap +0.41, p=0.00342); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.50 |
| current | 0.05 |
| goal_recog | 0.65 |
| insight_generic | 0.05 |
| insight_global | 0.05 |
| predicate_relax | 0.10 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.04 |
| goal_recog | 0.70 |
| insight_generic | 0.04 |
| insight_global | 0.04 |
| predicate_relax | 0.13 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.62 |
| current | 0.51 |
| goal_recog | 0.78 |
| insight_generic | 0.26 |
| insight_global | 0.26 |
| predicate_relax | 0.51 |
| random | 0.44 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.26 | 0.26 | 0.39 | 0.48 | 0.61 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.04 | 0.04 |
| ('GP', 'goal_recog') | 0.30 | 0.35 | 0.48 | 0.65 | 0.70 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.00 | 0.00 | 0.04 | 0.04 | 0.13 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 86.00 | 0.24 | 0.68 | 0.16 | 0.79 | 0.22 | 0.64 | 0.91 |
| current | 87.00 | 0.99 | 0.00 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 137.00 | 0.26 | 0.85 | 0.16 | 0.68 | 0.44 | 0.50 | 0.90 |
| insight_generic | 137.00 | 0.96 | 0.00 | 0.27 | 0.10 | 0.40 | 0.05 | 1.00 |
| insight_global | 137.00 | 0.96 | 0.00 | 0.27 | 0.10 | 0.40 | 0.05 | 1.00 |
| predicate_relax | 87.00 | 0.80 | 0.18 | 0.24 | 0.20 | 0.48 | 0.12 | 1.00 |
| random | 137.00 | 0.97 | 0.03 | 0.97 | 0.01 | 0.97 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.28 | 0.34 | 0.37 |
| current | 0.01 | 0.00 | 0.99 |
| goal_recog | 0.24 | 0.24 | 0.51 |
| insight_generic | 0.01 | 0.42 | 0.57 |
| insight_global | 0.01 | 0.76 | 0.23 |
| predicate_relax | 0.04 | 0.11 | 0.86 |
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
    GP   NaN       161    0.143      0.849

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

