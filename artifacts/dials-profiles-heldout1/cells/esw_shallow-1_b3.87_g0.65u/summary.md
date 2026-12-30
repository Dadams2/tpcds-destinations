# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=35 sessions; best trajectory goal_recog 0.18 vs best reference insight_global 0.06 (gap +0.12, p=0.00188); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.03 |
| current | 0.03 |
| goal_recog | 0.09 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.14 |
| current | 0.06 |
| goal_recog | 0.08 |
| insight_generic | 0.03 |
| insight_global | 0.06 |
| predicate_relax | 0.06 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.22 |
| current | 0.22 |
| goal_recog | 0.35 |
| insight_generic | 0.17 |
| insight_global | 0.28 |
| predicate_relax | 0.25 |
| random | 0.20 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.14 | 0.14 | 0.08 | 0.11 | 0.14 |
| ('GP', 'current') | 0.06 | 0.03 | 0.03 | 0.03 | 0.06 |
| ('GP', 'goal_recog') | 0.33 | 0.22 | 0.17 | 0.14 | 0.08 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'predicate_relax') | 0.06 | 0.08 | 0.03 | 0.03 | 0.06 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 443.00 | 0.87 | 0.16 | 0.15 | 0.16 | 0.39 | 0.09 | 0.97 |
| current | 457.00 | 0.99 | 0.01 | 1.00 | 0.00 | 1.00 | 0.01 | 1.00 |
| goal_recog | 1152.00 | 0.92 | 0.09 | 0.14 | 0.07 | 0.34 | 0.12 | 1.00 |
| insight_generic | 1152.00 | 0.96 | 0.00 | 0.36 | 0.09 | 0.45 | 0.04 | 1.00 |
| insight_global | 1152.00 | 0.95 | 0.03 | 0.36 | 0.10 | 0.45 | 0.05 | 1.00 |
| predicate_relax | 457.00 | 0.97 | 0.04 | 0.25 | 0.04 | 0.50 | 0.03 | 1.00 |
| random | 1152.00 | 1.00 | 0.00 | 0.91 | 0.00 | 0.91 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.04 | 0.52 | 0.44 |
| current | 0.01 | 0.03 | 0.96 |
| goal_recog | 0.04 | 0.42 | 0.55 |
| insight_generic | 0.01 | 0.40 | 0.59 |
| insight_global | 0.01 | 0.95 | 0.04 |
| predicate_relax | 0.01 | 0.15 | 0.84 |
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
    GP   NaN       290    0.193      0.187

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

