# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=17 sessions; best trajectory goal_recog 0.27 vs best reference current 0.02 (gap +0.25, p=0.000977); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.35 |
| current | 0.06 |
| goal_recog | 0.59 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.00 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.71 |
| current | 0.12 |
| goal_recog | 0.65 |
| insight_generic | 0.00 |
| insight_global | 0.00 |
| predicate_relax | 0.12 |
| random | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.49 |
| current | 0.40 |
| goal_recog | 0.72 |
| insight_generic | 0.26 |
| insight_global | 0.24 |
| predicate_relax | 0.39 |
| random | 0.29 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.06 | 0.06 | 0.18 | 0.29 | 0.12 |
| ('GP', 'current') | 0.00 | 0.00 | 0.00 | 0.06 | 0.00 |
| ('GP', 'goal_recog') | 0.06 | 0.18 | 0.23 | 0.47 | 0.47 |
| ('GP', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('GP', 'predicate_relax') | 0.00 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 151.00 | 0.76 | 0.16 | 0.30 | 0.33 | 0.38 | 0.22 | 1.00 |
| current | 156.00 | 0.97 | 0.03 | 1.00 | 0.04 | 1.00 | 0.03 | 1.00 |
| goal_recog | 339.00 | 0.66 | 0.43 | 0.10 | 0.36 | 0.50 | 0.26 | 1.00 |
| insight_generic | 339.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.52 | 0.00 | 1.00 |
| insight_global | 339.00 | 1.00 | 0.00 | 0.28 | 0.00 | 0.52 | 0.00 | 1.00 |
| predicate_relax | 156.00 | 0.92 | 0.10 | 0.20 | 0.12 | 0.48 | 0.07 | 1.00 |
| random | 339.00 | 1.00 | 0.00 | 0.91 | 0.00 | 0.91 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.07 | 0.44 | 0.49 |
| current | 0.03 | 0.03 | 0.94 |
| goal_recog | 0.08 | 0.35 | 0.57 |
| insight_generic | 0.00 | 0.47 | 0.53 |
| insight_global | 0.00 | 0.67 | 0.34 |
| predicate_relax | 0.03 | 0.15 | 0.82 |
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
    GP   NaN       229    0.074      0.289

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

