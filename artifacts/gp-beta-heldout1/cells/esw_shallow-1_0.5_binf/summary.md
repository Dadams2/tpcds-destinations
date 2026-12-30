# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=154 sessions; best trajectory goal_recog 0.82 vs best reference insight_global 0.10 (gap +0.71, p=7.4e-24); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.12 |
| goal_recog | 0.86 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.32 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.83 |
| current | 0.12 |
| goal_recog | 0.86 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.49 |
| random | 0.04 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.60 |
| current | 0.46 |
| goal_recog | 0.90 |
| insight_generic | 0.25 |
| insight_global | 0.30 |
| predicate_relax | 0.58 |
| random | 0.38 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.40 | 0.35 | 0.35 | 0.47 | 0.63 |
| ('GP', 'current') | 0.08 | 0.07 | 0.06 | 0.09 | 0.11 |
| ('GP', 'goal_recog') | 0.81 | 0.83 | 0.80 | 0.84 | 0.86 |
| ('GP', 'insight_generic') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('GP', 'predicate_relax') | 0.16 | 0.16 | 0.16 | 0.22 | 0.40 |
| ('GP', 'random') | 0.03 | 0.01 | 0.03 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1313.00 | 0.14 | 0.91 | 0.09 | 0.89 | 0.29 | 0.69 | 0.99 |
| current | 1342.00 | 0.83 | 0.20 | 1.00 | 0.17 | 1.00 | 0.14 | 1.00 |
| goal_recog | 2691.00 | 0.07 | 0.99 | 0.11 | 0.92 | 0.44 | 0.85 | 1.00 |
| insight_generic | 2691.00 | 0.93 | 0.03 | 0.31 | 0.11 | 0.53 | 0.07 | 1.00 |
| insight_global | 2691.00 | 0.91 | 0.03 | 0.31 | 0.13 | 0.53 | 0.11 | 1.00 |
| predicate_relax | 1342.00 | 0.41 | 0.65 | 0.23 | 0.61 | 0.54 | 0.39 | 1.00 |
| random | 2691.00 | 0.97 | 0.03 | 0.91 | 0.03 | 0.91 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.31 | 0.27 | 0.41 |
| current | 0.14 | 0.00 | 0.86 |
| goal_recog | 0.52 | 0.20 | 0.28 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.03 | 0.81 | 0.16 |
| predicate_relax | 0.25 | 0.10 | 0.65 |
| random | 0.01 | 0.02 | 0.98 |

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
    GP   NaN       294    0.595      0.606

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

