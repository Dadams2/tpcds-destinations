# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=255 sessions; best trajectory goal_recog 0.65 vs best reference insight_global 0.09 (gap +0.55, p=1.74e-33); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.06 |
| goal_recog | 0.77 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.12 |
| random | 0.03 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.77 |
| current | 0.11 |
| goal_recog | 0.78 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.21 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.47 |
| goal_recog | 0.82 |
| insight_generic | 0.22 |
| insight_global | 0.31 |
| predicate_relax | 0.49 |
| random | 0.37 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.31 | 0.28 | 0.30 | 0.31 | 0.44 |
| ('GP', 'current') | 0.05 | 0.04 | 0.04 | 0.05 | 0.07 |
| ('GP', 'goal_recog') | 0.55 | 0.58 | 0.66 | 0.72 | 0.77 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.08 | 0.08 | 0.10 | 0.10 | 0.12 |
| ('GP', 'random') | 0.01 | 0.02 | 0.01 | 0.01 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 4418.00 | 0.23 | 0.85 | 0.12 | 0.78 | 0.29 | 0.55 | 1.00 |
| current | 4522.00 | 0.90 | 0.11 | 1.00 | 0.10 | 1.00 | 0.08 | 1.00 |
| goal_recog | 9485.00 | 0.11 | 0.96 | 0.09 | 0.93 | 0.52 | 0.71 | 1.00 |
| insight_generic | 9485.00 | 0.96 | 0.02 | 0.27 | 0.03 | 0.44 | 0.07 | 1.00 |
| insight_global | 9485.00 | 0.91 | 0.09 | 0.27 | 0.09 | 0.44 | 0.10 | 1.00 |
| predicate_relax | 4522.00 | 0.79 | 0.20 | 0.20 | 0.22 | 0.45 | 0.17 | 1.00 |
| random | 9485.00 | 0.99 | 0.01 | 0.91 | 0.01 | 0.91 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.24 | 0.35 | 0.41 |
| current | 0.08 | 0.01 | 0.91 |
| goal_recog | 0.32 | 0.33 | 0.35 |
| insight_generic | 0.01 | 0.41 | 0.58 |
| insight_global | 0.02 | 0.90 | 0.08 |
| predicate_relax | 0.09 | 0.10 | 0.81 |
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
    GP   NaN       290    0.969      0.615

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

