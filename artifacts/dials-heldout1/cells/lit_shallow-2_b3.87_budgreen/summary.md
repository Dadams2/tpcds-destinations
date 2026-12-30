# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=189 sessions; best trajectory goal_recog 0.29 vs best reference insight_global 0.08 (gap +0.21, p=7.76e-11); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.27 |
| current | 0.06 |
| goal_recog | 0.34 |
| insight_generic | 0.05 |
| insight_global | 0.08 |
| predicate_relax | 0.14 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.58 |
| current | 0.12 |
| goal_recog | 0.54 |
| insight_generic | 0.05 |
| insight_global | 0.09 |
| predicate_relax | 0.19 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.45 |
| current | 0.41 |
| goal_recog | 0.54 |
| insight_generic | 0.27 |
| insight_global | 0.35 |
| predicate_relax | 0.44 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.19 | 0.23 | 0.28 | 0.28 | 0.54 |
| ('GP', 'current') | 0.04 | 0.04 | 0.06 | 0.08 | 0.12 |
| ('GP', 'goal_recog') | 0.23 | 0.28 | 0.35 | 0.38 | 0.52 |
| ('GP', 'insight_generic') | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.05 | 0.08 | 0.11 | 0.12 | 0.20 |
| ('GP', 'random') | 0.03 | 0.02 | 0.01 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 968.00 | 0.49 | 0.53 | 0.13 | 0.55 | 0.34 | 0.38 | 0.99 |
| current | 1003.00 | 0.94 | 0.09 | 1.00 | 0.06 | 1.00 | 0.05 | 1.00 |
| goal_recog | 1654.00 | 0.53 | 0.54 | 0.35 | 0.42 | 0.72 | 0.30 | 1.00 |
| insight_generic | 1654.00 | 0.96 | 0.03 | 0.40 | 0.05 | 0.61 | 0.05 | 1.00 |
| insight_global | 1654.00 | 0.94 | 0.07 | 0.40 | 0.07 | 0.61 | 0.08 | 1.00 |
| predicate_relax | 1003.00 | 0.80 | 0.17 | 0.20 | 0.18 | 0.48 | 0.15 | 1.00 |
| random | 1654.00 | 0.99 | 0.01 | 0.84 | 0.01 | 0.84 | 0.01 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.40 | 0.46 |
| current | 0.05 | 0.04 | 0.90 |
| goal_recog | 0.13 | 0.40 | 0.48 |
| insight_generic | 0.01 | 0.32 | 0.67 |
| insight_global | 0.02 | 0.63 | 0.35 |
| predicate_relax | 0.06 | 0.10 | 0.83 |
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
    GP   NaN       321    0.623      0.637

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

