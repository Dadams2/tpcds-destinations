# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=45 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.07 (gap +0.22, p=0.00529); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.13 |
| current | 0.00 |
| goal_recog | 0.29 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.09 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.42 |
| current | 0.08 |
| goal_recog | 0.47 |
| insight_generic | 0.03 |
| insight_global | 0.05 |
| predicate_relax | 0.15 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.38 |
| goal_recog | 0.47 |
| insight_generic | 0.24 |
| insight_global | 0.25 |
| predicate_relax | 0.43 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.32 | 0.30 | 0.27 | 0.42 | 0.42 |
| ('GP', 'current') | 0.07 | 0.05 | 0.05 | 0.09 | 0.09 |
| ('GP', 'goal_recog') | 0.36 | 0.42 | 0.39 | 0.44 | 0.47 |
| ('GP', 'insight_generic') | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |
| ('GP', 'insight_global') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'predicate_relax') | 0.09 | 0.05 | 0.09 | 0.17 | 0.15 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.05 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 187.00 | 0.65 | 0.45 | 0.07 | 0.31 | 0.25 | 0.21 | 0.99 |
| current | 191.00 | 0.98 | 0.00 | 1.00 | 0.00 | 1.00 | 0.04 | 1.00 |
| goal_recog | 353.00 | 0.68 | 0.34 | 0.27 | 0.27 | 0.66 | 0.27 | 1.00 |
| insight_generic | 353.00 | 0.96 | 0.00 | 0.30 | 0.00 | 0.38 | 0.07 | 1.00 |
| insight_global | 353.00 | 0.94 | 0.00 | 0.30 | 0.03 | 0.38 | 0.09 | 1.00 |
| predicate_relax | 191.00 | 0.89 | 0.04 | 0.26 | 0.10 | 0.50 | 0.10 | 1.00 |
| random | 353.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 0.98 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.12 | 0.40 | 0.47 |
| current | 0.04 | 0.01 | 0.96 |
| goal_recog | 0.13 | 0.36 | 0.51 |
| insight_generic | 0.01 | 0.45 | 0.54 |
| insight_global | 0.02 | 0.75 | 0.23 |
| predicate_relax | 0.04 | 0.11 | 0.85 |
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
    GP   NaN       161    0.366      0.466

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

