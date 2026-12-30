# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=54 sessions; best trajectory attention_belief 0.42 vs best reference insight_global 0.11 (gap +0.31, p=0.00118); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.39 |
| current | 0.06 |
| goal_recog | 0.26 |
| insight_generic | 0.07 |
| insight_global | 0.11 |
| predicate_relax | 0.19 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.86 |
| current | 0.09 |
| goal_recog | 0.51 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.20 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.34 |
| goal_recog | 0.38 |
| insight_generic | 0.35 |
| insight_global | 0.38 |
| predicate_relax | 0.40 |
| random | 0.31 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.54 | 0.54 | 0.76 | 0.73 | 0.86 |
| ('GP', 'current') | 0.04 | 0.04 | 0.07 | 0.07 | 0.09 |
| ('GP', 'goal_recog') | 0.34 | 0.34 | 0.51 | 0.49 | 0.51 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.10 | 0.10 | 0.16 | 0.20 | 0.20 |
| ('GP', 'random') | 0.01 | 0.01 | 0.04 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 88.00 | 0.53 | 0.27 | 0.22 | 0.48 | 0.47 | 0.50 | 0.98 |
| current | 88.00 | 0.98 | 0.00 | 1.00 | 0.00 | 1.00 | 0.06 | 1.00 |
| goal_recog | 103.00 | 0.80 | 0.27 | 0.71 | 0.17 | 0.80 | 0.26 | 1.00 |
| insight_generic | 103.00 | 0.94 | 0.00 | 0.20 | 0.10 | 0.59 | 0.06 | 1.00 |
| insight_global | 103.00 | 0.91 | 0.00 | 0.20 | 0.15 | 0.59 | 0.12 | 1.00 |
| predicate_relax | 88.00 | 0.67 | 0.41 | 0.23 | 0.29 | 1.00 | 0.16 | 1.00 |
| random | 103.00 | 1.00 | 0.00 | 0.81 | 0.00 | 0.81 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.26 | 0.37 | 0.38 |
| current | 0.06 | 0.01 | 0.93 |
| goal_recog | 0.12 | 0.30 | 0.58 |
| insight_generic | 0.01 | 0.28 | 0.70 |
| insight_global | 0.02 | 0.59 | 0.39 |
| predicate_relax | 0.12 | 0.04 | 0.83 |
| random | 0.00 | 0.06 | 0.94 |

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
    GP   NaN       321    0.377      0.508

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

