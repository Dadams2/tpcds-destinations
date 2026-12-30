# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=84 sessions; best trajectory goal_recog 0.14 vs best reference insight_global 0.07 (gap +0.07, p=0.0919); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.05 |
| current | 0.01 |
| goal_recog | 0.11 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.04 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.07 |
| current | 0.01 |
| goal_recog | 0.16 |
| insight_generic | 0.05 |
| insight_global | 0.07 |
| predicate_relax | 0.07 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.34 |
| current | 0.35 |
| goal_recog | 0.38 |
| insight_generic | 0.25 |
| insight_global | 0.34 |
| predicate_relax | 0.34 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.12 | 0.08 | 0.08 | 0.05 | 0.07 |
| ('GP', 'current') | 0.00 | 0.00 | 0.02 | 0.02 | 0.01 |
| ('GP', 'goal_recog') | 0.16 | 0.15 | 0.16 | 0.14 | 0.15 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.00 | 0.01 | 0.03 | 0.02 | 0.07 |
| ('GP', 'random') | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 385.00 | 0.79 | 0.21 | 0.22 | 0.17 | 0.32 | 0.11 | 0.98 |
| current | 402.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.03 | 1.00 |
| goal_recog | 716.00 | 0.82 | 0.19 | 0.27 | 0.14 | 0.63 | 0.11 | 1.00 |
| insight_generic | 716.00 | 0.98 | 0.00 | 0.29 | 0.04 | 0.59 | 0.03 | 1.00 |
| insight_global | 716.00 | 0.97 | 0.00 | 0.29 | 0.04 | 0.59 | 0.04 | 1.00 |
| predicate_relax | 402.00 | 0.90 | 0.11 | 0.20 | 0.09 | 0.53 | 0.06 | 1.00 |
| random | 716.00 | 1.00 | 0.00 | 0.87 | 0.00 | 0.87 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.06 | 0.51 | 0.43 |
| current | 0.03 | 0.04 | 0.93 |
| goal_recog | 0.05 | 0.42 | 0.53 |
| insight_generic | 0.01 | 0.33 | 0.67 |
| insight_global | 0.01 | 0.67 | 0.33 |
| predicate_relax | 0.03 | 0.18 | 0.79 |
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
    GP   NaN       321    0.271      0.251

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

