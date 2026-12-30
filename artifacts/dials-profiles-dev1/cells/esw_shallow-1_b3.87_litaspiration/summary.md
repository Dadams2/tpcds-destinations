# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=108 sessions; best trajectory goal_recog 0.62 vs best reference insight_global 0.10 (gap +0.52, p=5.99e-13); signal PASS

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.38 |
| current | 0.09 |
| goal_recog | 0.63 |
| insight_generic | 0.06 |
| insight_global | 0.10 |
| predicate_relax | 0.19 |
| random | 0.04 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.78 |
| current | 0.14 |
| goal_recog | 0.68 |
| insight_generic | 0.06 |
| insight_global | 0.11 |
| predicate_relax | 0.26 |
| random | 0.05 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.48 |
| current | 0.42 |
| goal_recog | 0.69 |
| insight_generic | 0.25 |
| insight_global | 0.28 |
| predicate_relax | 0.46 |
| random | 0.33 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.48 | 0.39 | 0.47 | 0.52 | 0.68 |
| ('GP', 'current') | 0.14 | 0.08 | 0.07 | 0.11 | 0.15 |
| ('GP', 'goal_recog') | 0.62 | 0.60 | 0.66 | 0.68 | 0.68 |
| ('GP', 'insight_generic') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('GP', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('GP', 'predicate_relax') | 0.14 | 0.10 | 0.13 | 0.18 | 0.21 |
| ('GP', 'random') | 0.03 | 0.02 | 0.04 | 0.09 | 0.04 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 590.00 | 0.18 | 0.88 | 0.17 | 0.85 | 0.38 | 0.63 | 0.97 |
| current | 604.00 | 0.86 | 0.16 | 1.00 | 0.15 | 1.00 | 0.11 | 1.00 |
| goal_recog | 1133.00 | 0.23 | 0.89 | 0.06 | 0.72 | 0.30 | 0.64 | 1.00 |
| insight_generic | 1133.00 | 0.95 | 0.01 | 0.37 | 0.08 | 0.62 | 0.05 | 1.00 |
| insight_global | 1133.00 | 0.92 | 0.04 | 0.37 | 0.13 | 0.62 | 0.09 | 1.00 |
| predicate_relax | 604.00 | 0.76 | 0.24 | 0.21 | 0.22 | 0.52 | 0.19 | 1.00 |
| random | 1133.00 | 0.98 | 0.03 | 0.94 | 0.02 | 0.94 | 0.02 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.32 | 0.30 | 0.38 |
| current | 0.11 | 0.00 | 0.89 |
| goal_recog | 0.30 | 0.27 | 0.43 |
| insight_generic | 0.01 | 0.41 | 0.58 |
| insight_global | 0.02 | 0.81 | 0.17 |
| predicate_relax | 0.12 | 0.05 | 0.84 |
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
    GP   NaN       313    0.431      0.601

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

