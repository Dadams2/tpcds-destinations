# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=38 sessions; best trajectory goal_recog 0.32 vs best reference insight_global 0.05 (gap +0.27, p=0.0043); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.21 |
| current | 0.05 |
| goal_recog | 0.26 |
| insight_generic | 0.00 |
| insight_global | 0.05 |
| predicate_relax | 0.08 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.07 |
| goal_recog | 0.25 |
| insight_generic | 0.00 |
| insight_global | 0.05 |
| predicate_relax | 0.09 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.41 |
| current | 0.38 |
| goal_recog | 0.53 |
| insight_generic | 0.19 |
| insight_global | 0.24 |
| predicate_relax | 0.37 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.34 | 0.29 | 0.25 | 0.25 | 0.23 |
| ('GP', 'current') | 0.04 | 0.04 | 0.07 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.39 | 0.32 | 0.27 | 0.27 | 0.25 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'predicate_relax') | 0.04 | 0.04 | 0.09 | 0.09 | 0.09 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 161.00 | 0.78 | 0.28 | 0.12 | 0.17 | 0.27 | 0.17 | 0.96 |
| current | 165.00 | 0.99 | 0.00 | 1.00 | 0.02 | 1.00 | 0.01 | 1.00 |
| goal_recog | 300.00 | 0.90 | 0.08 | 0.10 | 0.09 | 0.44 | 0.13 | 0.99 |
| insight_generic | 300.00 | 1.00 | 0.00 | 0.30 | 0.00 | 0.30 | 0.00 | 1.00 |
| insight_global | 300.00 | 0.99 | 0.00 | 0.30 | 0.00 | 0.30 | 0.04 | 1.00 |
| predicate_relax | 165.00 | 0.98 | 0.00 | 0.22 | 0.02 | 0.50 | 0.02 | 1.00 |
| random | 300.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.46 | 0.47 |
| current | 0.01 | 0.03 | 0.96 |
| goal_recog | 0.06 | 0.42 | 0.52 |
| insight_generic | 0.00 | 0.46 | 0.54 |
| insight_global | 0.01 | 0.75 | 0.24 |
| predicate_relax | 0.01 | 0.11 | 0.88 |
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
    GP   NaN       161    0.273      0.292

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

