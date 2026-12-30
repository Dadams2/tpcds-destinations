# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=152 sessions; best trajectory goal_recog 0.27 vs best reference insight_global 0.09 (gap +0.19, p=8.56e-08); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.23 |
| current | 0.05 |
| goal_recog | 0.31 |
| insight_generic | 0.07 |
| insight_global | 0.09 |
| predicate_relax | 0.11 |
| random | 0.01 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.57 |
| current | 0.12 |
| goal_recog | 0.55 |
| insight_generic | 0.06 |
| insight_global | 0.09 |
| predicate_relax | 0.18 |
| random | 0.03 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.44 |
| current | 0.41 |
| goal_recog | 0.52 |
| insight_generic | 0.28 |
| insight_global | 0.37 |
| predicate_relax | 0.43 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.19 | 0.20 | 0.26 | 0.27 | 0.56 |
| ('GP', 'current') | 0.06 | 0.04 | 0.07 | 0.09 | 0.12 |
| ('GP', 'goal_recog') | 0.23 | 0.27 | 0.35 | 0.36 | 0.54 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('GP', 'predicate_relax') | 0.06 | 0.07 | 0.10 | 0.11 | 0.19 |
| ('GP', 'random') | 0.04 | 0.03 | 0.02 | 0.04 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 589.00 | 0.49 | 0.53 | 0.12 | 0.52 | 0.29 | 0.36 | 0.99 |
| current | 609.00 | 0.95 | 0.07 | 1.00 | 0.05 | 1.00 | 0.06 | 1.00 |
| goal_recog | 1081.00 | 0.57 | 0.55 | 0.30 | 0.38 | 0.68 | 0.29 | 1.00 |
| insight_generic | 1081.00 | 0.94 | 0.06 | 0.41 | 0.08 | 0.61 | 0.07 | 1.00 |
| insight_global | 1081.00 | 0.94 | 0.06 | 0.41 | 0.08 | 0.61 | 0.10 | 1.00 |
| predicate_relax | 609.00 | 0.81 | 0.17 | 0.22 | 0.18 | 0.51 | 0.14 | 1.00 |
| random | 1081.00 | 0.99 | 0.01 | 0.88 | 0.01 | 0.88 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.14 | 0.41 | 0.46 |
| current | 0.06 | 0.03 | 0.91 |
| goal_recog | 0.12 | 0.37 | 0.51 |
| insight_generic | 0.01 | 0.33 | 0.66 |
| insight_global | 0.02 | 0.65 | 0.33 |
| predicate_relax | 0.05 | 0.10 | 0.84 |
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
    GP   NaN       321    0.508      0.635

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

