# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=39 sessions; best trajectory goal_recog 0.22 vs best reference insight_global 0.05 (gap +0.16, p=0.0164); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.03 |
| goal_recog | 0.18 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.12 |
| current | 0.05 |
| goal_recog | 0.23 |
| insight_generic | 0.02 |
| insight_global | 0.05 |
| predicate_relax | 0.05 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.29 |
| current | 0.30 |
| goal_recog | 0.45 |
| insight_generic | 0.26 |
| insight_global | 0.37 |
| predicate_relax | 0.31 |
| random | 0.24 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.21 | 0.14 | 0.23 | 0.09 | 0.09 |
| ('GP', 'current') | 0.05 | 0.05 | 0.12 | 0.05 | 0.05 |
| ('GP', 'goal_recog') | 0.23 | 0.26 | 0.33 | 0.21 | 0.23 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.05 | 0.05 | 0.09 | 0.02 | 0.05 |
| ('GP', 'random') | 0.02 | 0.05 | 0.05 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 153.00 | 0.83 | 0.24 | 0.14 | 0.17 | 0.30 | 0.12 | 0.98 |
| current | 153.00 | 0.98 | 0.00 | 1.00 | 0.01 | 1.00 | 0.04 | 1.00 |
| goal_recog | 311.00 | 0.88 | 0.06 | 0.24 | 0.19 | 0.49 | 0.17 | 1.00 |
| insight_generic | 311.00 | 1.00 | 0.00 | 0.29 | 0.01 | 0.48 | 0.00 | 1.00 |
| insight_global | 311.00 | 0.99 | 0.00 | 0.29 | 0.01 | 0.48 | 0.01 | 1.00 |
| predicate_relax | 153.00 | 0.96 | 0.05 | 0.16 | 0.04 | 0.43 | 0.04 | 1.00 |
| random | 311.00 | 1.00 | 0.00 | 0.87 | 0.00 | 0.87 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.05 | 0.53 | 0.42 |
| current | 0.04 | 0.03 | 0.93 |
| goal_recog | 0.06 | 0.41 | 0.54 |
| insight_generic | 0.00 | 0.37 | 0.63 |
| insight_global | 0.00 | 0.76 | 0.23 |
| predicate_relax | 0.01 | 0.20 | 0.78 |
| random | 0.00 | 0.04 | 0.96 |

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
    GP   NaN       321    0.134      0.245

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

