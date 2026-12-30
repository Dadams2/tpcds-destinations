# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- GP: n=32 sessions; best trajectory goal_recog 0.26 vs best reference insight_global 0.09 (gap +0.16, p=0.0662); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.16 |
| current | 0.00 |
| goal_recog | 0.25 |
| insight_generic | 0.03 |
| insight_global | 0.09 |
| predicate_relax | 0.03 |
| random | 0.00 |

hit@5, search methods, unique, 1 step before arrival:

| method | GP |
|---|---|
| attention_belief | 0.40 |
| current | 0.07 |
| goal_recog | 0.40 |
| insight_generic | 0.02 |
| insight_global | 0.07 |
| predicate_relax | 0.07 |
| random | 0.02 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | GP |
|---|---|
| attention_belief | 0.33 |
| current | 0.33 |
| goal_recog | 0.44 |
| insight_generic | 0.22 |
| insight_global | 0.29 |
| predicate_relax | 0.32 |
| random | 0.28 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('GP', 'attention_belief') | 0.33 | 0.33 | 0.30 | 0.40 | 0.40 |
| ('GP', 'current') | 0.05 | 0.05 | 0.05 | 0.07 | 0.07 |
| ('GP', 'goal_recog') | 0.37 | 0.40 | 0.40 | 0.40 | 0.42 |
| ('GP', 'insight_generic') | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| ('GP', 'insight_global') | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| ('GP', 'predicate_relax') | 0.05 | 0.07 | 0.05 | 0.09 | 0.07 |
| ('GP', 'random') | 0.00 | 0.00 | 0.02 | 0.02 | 0.02 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| attention_belief | 119.00 | 0.73 | 0.27 | 0.17 | 0.18 | 0.35 | 0.17 | 0.96 |
| current | 132.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| goal_recog | 272.00 | 0.88 | 0.09 | 0.21 | 0.07 | 0.52 | 0.15 | 1.00 |
| insight_generic | 272.00 | 0.97 | 0.00 | 0.30 | 0.00 | 0.52 | 0.04 | 1.00 |
| insight_global | 272.00 | 0.96 | 0.00 | 0.30 | 0.03 | 0.52 | 0.08 | 1.00 |
| predicate_relax | 132.00 | 0.97 | 0.00 | 0.26 | 0.04 | 0.50 | 0.03 | 1.00 |
| random | 272.00 | 1.00 | 0.00 | 0.85 | 0.00 | 0.85 | 0.00 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| attention_belief | 0.06 | 0.39 | 0.55 |
| current | 0.00 | 0.00 | 1.00 |
| goal_recog | 0.06 | 0.41 | 0.54 |
| insight_generic | 0.01 | 0.44 | 0.55 |
| insight_global | 0.02 | 0.76 | 0.23 |
| predicate_relax | 0.01 | 0.11 | 0.88 |
| random | 0.00 | 0.01 | 0.98 |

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
    GP   NaN       161    0.267      0.385

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

Series([], )

