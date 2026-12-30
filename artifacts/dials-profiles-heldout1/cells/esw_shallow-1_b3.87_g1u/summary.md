# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=11 sessions; best trajectory goal_recog 0.15 vs best reference insight_generic 0.27 (gap -0.12, p=0.848); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.09 |
| current | 0.09 |
| goal_recog | 0.09 |
| insight_generic | 0.27 |
| insight_global | 0.27 |
| predicate_relax | 0.09 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.09 |
| current | 0.09 |
| goal_recog | 0.09 |
| insight_generic | 0.27 |
| insight_global | 0.27 |
| predicate_relax | 0.09 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.26 |
| current | 0.29 |
| goal_recog | 0.37 |
| insight_generic | 0.35 |
| insight_global | 0.41 |
| predicate_relax | 0.29 |
| random | 0.23 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.27 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'current') | 0.27 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.27 | 0.09 | 0.09 | 0.09 | 0.18 |
| ('GP', 'insight_generic') | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 |
| ('GP', 'insight_global') | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 |
| ('GP', 'predicate_relax') | 0.27 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 185.00 | 0.87 | 0.20 | 0.15 | 0.15 | 0.34 | 0.10 | 1.00 |
| current | 188.00 | 0.96 | 0.02 | 1.00 | 0.02 | 1.00 | 0.05 | 1.00 |
| goal_recog | 517.00 | 0.99 | 0.00 | 0.08 | 0.00 | 0.20 | 0.04 | 0.99 |
| insight_generic | 517.00 | 0.48 | 0.67 | 0.29 | 0.57 | 0.45 | 0.29 | 1.00 |
| insight_global | 517.00 | 0.48 | 0.67 | 0.29 | 0.57 | 0.45 | 0.29 | 1.00 |
| predicate_relax | 188.00 | 0.93 | 0.06 | 0.19 | 0.05 | 0.45 | 0.09 | 1.00 |
| random | 517.00 | 0.99 | 0.02 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.06 | 0.51 | 0.44 |
| current | 0.05 | 0.01 | 0.94 |
| goal_recog | 0.02 | 0.41 | 0.57 |
| insight_generic | 0.06 | 0.26 | 0.68 |
| insight_global | 0.06 | 0.78 | 0.17 |
| predicate_relax | 0.03 | 0.10 | 0.87 |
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
    GP   NaN       290    0.107      0.192

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

