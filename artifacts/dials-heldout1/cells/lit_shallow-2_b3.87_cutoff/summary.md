# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=150 sessions; best trajectory goal_recog 0.34 vs best reference insight_global 0.06 (gap +0.28, p=1.78e-13); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.25 |
| current | 0.03 |
| goal_recog | 0.29 |
| insight_generic | 0.05 |
| insight_global | 0.06 |
| predicate_relax | 0.12 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.09 |
| goal_recog | 0.46 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.21 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.43 |
| current | 0.41 |
| goal_recog | 0.54 |
| insight_generic | 0.26 |
| insight_global | 0.31 |
| predicate_relax | 0.45 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.31 | 0.27 | 0.30 | 0.30 | 0.47 |
| ('GP', 'current') | 0.06 | 0.06 | 0.07 | 0.06 | 0.09 |
| ('GP', 'goal_recog') | 0.37 | 0.37 | 0.41 | 0.35 | 0.45 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.08 | 0.07 | 0.11 | 0.09 | 0.16 |
| ('GP', 'random') | 0.04 | 0.03 | 0.01 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1465.00 | 0.50 | 0.52 | 0.11 | 0.48 | 0.30 | 0.38 | 0.99 |
| current | 1560.00 | 0.95 | 0.07 | 1.00 | 0.05 | 1.00 | 0.04 | 1.00 |
| goal_recog | 1984.00 | 0.48 | 0.56 | 0.12 | 0.48 | 0.34 | 0.39 | 1.00 |
| insight_generic | 1984.00 | 0.97 | 0.00 | 0.31 | 0.04 | 0.48 | 0.04 | 1.00 |
| insight_global | 1984.00 | 0.96 | 0.00 | 0.31 | 0.04 | 0.48 | 0.05 | 1.00 |
| predicate_relax | 1560.00 | 0.85 | 0.11 | 0.17 | 0.12 | 0.46 | 0.12 | 1.00 |
| random | 1984.00 | 0.99 | 0.02 | 0.87 | 0.01 | 0.87 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.43 | 0.43 |
| current | 0.04 | 0.09 | 0.87 |
| goal_recog | 0.15 | 0.31 | 0.53 |
| insight_generic | 0.01 | 0.30 | 0.69 |
| insight_global | 0.01 | 0.62 | 0.37 |
| predicate_relax | 0.05 | 0.14 | 0.81 |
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
    GP   NaN       321    0.502      0.719

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

