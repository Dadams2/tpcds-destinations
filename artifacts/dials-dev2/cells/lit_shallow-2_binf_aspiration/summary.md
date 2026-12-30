# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=133 sessions; best trajectory goal_recog 0.37 vs best reference insight_global 0.08 (gap +0.29, p=2.94e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.32 |
| current | 0.03 |
| goal_recog | 0.45 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.18 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.61 |
| current | 0.05 |
| goal_recog | 0.58 |
| insight_generic | 0.04 |
| insight_global | 0.07 |
| predicate_relax | 0.30 |
| random | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.47 |
| current | 0.40 |
| goal_recog | 0.62 |
| insight_generic | 0.26 |
| insight_global | 0.29 |
| predicate_relax | 0.45 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.21 | 0.28 | 0.27 | 0.41 | 0.52 |
| ('GP', 'current') | 0.03 | 0.03 | 0.03 | 0.06 | 0.06 |
| ('GP', 'goal_recog') | 0.26 | 0.34 | 0.43 | 0.51 | 0.57 |
| ('GP', 'insight_generic') | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.03 | 0.12 | 0.10 | 0.24 | 0.26 |
| ('GP', 'random') | 0.01 | 0.01 | 0.02 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 866.00 | 0.28 | 0.81 | 0.07 | 0.77 | 0.30 | 0.48 | 1.00 |
| current | 884.00 | 0.96 | 0.05 | 1.00 | 0.04 | 1.00 | 0.05 | 1.00 |
| goal_recog | 1533.00 | 0.45 | 0.64 | 0.09 | 0.49 | 0.30 | 0.39 | 1.00 |
| insight_generic | 1533.00 | 0.97 | 0.03 | 0.25 | 0.06 | 0.46 | 0.04 | 1.00 |
| insight_global | 1533.00 | 0.92 | 0.03 | 0.25 | 0.15 | 0.46 | 0.11 | 1.00 |
| predicate_relax | 884.00 | 0.56 | 0.40 | 0.17 | 0.41 | 0.49 | 0.30 | 1.00 |
| random | 1533.00 | 0.99 | 0.02 | 0.90 | 0.01 | 0.90 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.19 | 0.29 | 0.53 |
| current | 0.05 | 0.04 | 0.91 |
| goal_recog | 0.18 | 0.41 | 0.41 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.03 | 0.80 | 0.17 |
| predicate_relax | 0.16 | 0.10 | 0.74 |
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
    GP   NaN       161    0.919      0.726

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

