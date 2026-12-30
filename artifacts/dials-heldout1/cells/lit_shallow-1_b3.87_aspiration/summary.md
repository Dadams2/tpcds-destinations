# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=224 sessions; best trajectory attention_belief 0.37 vs best reference insight_global 0.10 (gap +0.28, p=2.36e-15); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.06 |
| goal_recog | 0.28 |
| insight_generic | 0.05 |
| insight_global | 0.10 |
| predicate_relax | 0.16 |
| random | 0.02 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.07 |
| goal_recog | 0.40 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.21 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.38 |
| goal_recog | 0.42 |
| insight_generic | 0.27 |
| insight_global | 0.34 |
| predicate_relax | 0.45 |
| random | 0.32 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.44 | 0.39 | 0.42 | 0.42 | 0.62 |
| ('GP', 'current') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.28 | 0.27 | 0.33 | 0.33 | 0.39 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.11 | 0.12 | 0.14 | 0.14 | 0.20 |
| ('GP', 'random') | 0.04 | 0.03 | 0.03 | 0.03 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 1937.00 | 0.48 | 0.58 | 0.21 | 0.48 | 0.56 | 0.40 | 1.00 |
| current | 2027.00 | 0.95 | 0.03 | 1.00 | 0.06 | 1.00 | 0.06 | 1.00 |
| goal_recog | 2483.00 | 0.67 | 0.39 | 0.24 | 0.28 | 0.57 | 0.25 | 1.00 |
| insight_generic | 2483.00 | 0.98 | 0.02 | 0.41 | 0.03 | 0.61 | 0.03 | 1.00 |
| insight_global | 2483.00 | 0.96 | 0.04 | 0.41 | 0.05 | 0.61 | 0.05 | 1.00 |
| predicate_relax | 2027.00 | 0.81 | 0.17 | 0.21 | 0.16 | 0.44 | 0.15 | 1.00 |
| random | 2483.00 | 0.98 | 0.02 | 0.76 | 0.02 | 0.76 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.17 | 0.43 | 0.40 |
| current | 0.06 | 0.10 | 0.83 |
| goal_recog | 0.10 | 0.39 | 0.51 |
| insight_generic | 0.01 | 0.30 | 0.69 |
| insight_global | 0.01 | 0.65 | 0.34 |
| predicate_relax | 0.06 | 0.15 | 0.79 |
| random | 0.00 | 0.08 | 0.92 |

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
    GP   NaN       321    0.907      0.635

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

