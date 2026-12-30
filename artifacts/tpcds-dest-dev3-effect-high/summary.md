# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- G1 beta=3.87: n=118 sessions; best trajectory goal_recog 0.40 vs best reference insight_generic 0.13 (gap +0.27, p=4e-09); signal PASS
- G2: n=117 sessions; best trajectory goal_recog 0.14 vs best reference insight_generic 0.13 (gap +0.01, p=0.13); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| aide_tree | 0.36 | 0.24 |
| attention_belief | 0.24 | 0.15 |
| crowd | 0.00 | 0.00 |
| current | 0.14 | 0.09 |
| dsm_box | 0.08 | 0.09 |
| goal_recog | 0.61 | 0.45 |
| goal_recog_matched | 0.61 | 0.47 |
| gru | 0.19 | 0.24 |
| gru_same | 0.25 | 0.24 |
| implicit_labels | 0.00 | 0.00 |
| insight_context | 0.25 | 0.15 |
| insight_generic | 0.13 | 0.13 |
| insight_global | 0.13 | 0.13 |
| markov | 0.20 | 0.16 |
| markov_same | 0.22 | 0.23 |
| predicate_relax | 0.25 | 0.26 |
| random | 0.02 | 0.03 |
| subgroup_beam | 0.09 | 0.10 |
| transformer | 0.19 | 0.18 |
| transformer_same | 0.23 | 0.24 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| aide_tree | 0.52 | 0.37 |
| attention_belief | 0.79 | 0.62 |
| crowd | 0.00 | 0.00 |
| current | 0.56 | 0.39 |
| dsm_box | 0.29 | 0.32 |
| goal_recog | 0.76 | 0.68 |
| goal_recog_matched | 0.76 | 0.71 |
| gru | 0.16 | 0.30 |
| gru_same | 0.18 | 0.32 |
| implicit_labels | 0.01 | 0.02 |
| insight_context | 0.78 | 0.62 |
| insight_generic | 0.13 | 0.13 |
| insight_global | 0.13 | 0.13 |
| markov | 0.14 | 0.10 |
| markov_same | 0.13 | 0.25 |
| predicate_relax | 0.34 | 0.45 |
| random | 0.12 | 0.11 |
| subgroup_beam | 0.10 | 0.10 |
| transformer | 0.17 | 0.23 |
| transformer_same | 0.15 | 0.25 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| aide_tree | 0.58 | 0.48 |
| attention_belief | 0.63 | 0.51 |
| crowd | 0.19 | 0.18 |
| current | 0.58 | 0.49 |
| dsm_box | 0.56 | 0.47 |
| goal_recog | 0.84 | 0.66 |
| goal_recog_matched | 0.84 | 0.69 |
| gru | 0.55 | 0.52 |
| gru_same | 0.60 | 0.56 |
| implicit_labels | 0.51 | 0.44 |
| insight_context | 0.62 | 0.51 |
| insight_generic | 0.29 | 0.27 |
| insight_global | 0.29 | 0.27 |
| markov | 0.57 | 0.47 |
| markov_same | 0.59 | 0.56 |
| predicate_relax | 0.59 | 0.54 |
| random | 0.41 | 0.39 |
| subgroup_beam | 0.28 | 0.27 |
| transformer | 0.56 | 0.51 |
| transformer_same | 0.56 | 0.55 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=3.87', 'aide_tree') | 0.02 | 0.13 | 0.29 | 0.37 | 0.52 |
| ('G1 beta=3.87', 'attention_belief') | 0.04 | 0.13 | 0.25 | 0.22 | 0.62 |
| ('G1 beta=3.87', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'current') | 0.02 | 0.05 | 0.14 | 0.09 | 0.40 |
| ('G1 beta=3.87', 'dsm_box') | 0.00 | 0.02 | 0.07 | 0.07 | 0.22 |
| ('G1 beta=3.87', 'goal_recog') | 0.07 | 0.31 | 0.56 | 0.60 | 0.77 |
| ('G1 beta=3.87', 'goal_recog_matched') | 0.07 | 0.31 | 0.56 | 0.60 | 0.77 |
| ('G1 beta=3.87', 'gru') | 0.05 | 0.08 | 0.16 | 0.17 | 0.18 |
| ('G1 beta=3.87', 'gru_same') | 0.03 | 0.12 | 0.14 | 0.21 | 0.18 |
| ('G1 beta=3.87', 'implicit_labels') | 0.00 | 0.01 | 0.01 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'insight_context') | 0.04 | 0.13 | 0.26 | 0.23 | 0.62 |
| ('G1 beta=3.87', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'markov') | 0.03 | 0.08 | 0.08 | 0.17 | 0.15 |
| ('G1 beta=3.87', 'markov_same') | 0.02 | 0.08 | 0.11 | 0.18 | 0.13 |
| ('G1 beta=3.87', 'predicate_relax') | 0.02 | 0.09 | 0.12 | 0.20 | 0.29 |
| ('G1 beta=3.87', 'random') | 0.02 | 0.02 | 0.02 | 0.02 | 0.07 |
| ('G1 beta=3.87', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=3.87', 'transformer') | 0.05 | 0.08 | 0.13 | 0.16 | 0.18 |
| ('G1 beta=3.87', 'transformer_same') | 0.06 | 0.11 | 0.14 | 0.18 | 0.16 |
| ('G2', 'aide_tree') | 0.00 | 0.02 | 0.04 | 0.10 | 0.25 |
| ('G2', 'attention_belief') | 0.00 | 0.03 | 0.03 | 0.07 | 0.27 |
| ('G2', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G2', 'current') | 0.00 | 0.01 | 0.00 | 0.03 | 0.18 |
| ('G2', 'dsm_box') | 0.00 | 0.00 | 0.02 | 0.02 | 0.14 |
| ('G2', 'goal_recog') | 0.00 | 0.03 | 0.10 | 0.24 | 0.48 |
| ('G2', 'goal_recog_matched') | 0.00 | 0.04 | 0.14 | 0.27 | 0.51 |
| ('G2', 'gru') | 0.00 | 0.03 | 0.05 | 0.05 | 0.21 |
| ('G2', 'gru_same') | 0.00 | 0.03 | 0.04 | 0.08 | 0.23 |
| ('G2', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G2', 'insight_context') | 0.00 | 0.02 | 0.03 | 0.07 | 0.28 |
| ('G2', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G2', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G2', 'markov') | 0.00 | 0.03 | 0.03 | 0.07 | 0.14 |
| ('G2', 'markov_same') | 0.00 | 0.01 | 0.01 | 0.05 | 0.21 |
| ('G2', 'predicate_relax') | 0.00 | 0.03 | 0.02 | 0.09 | 0.27 |
| ('G2', 'random') | 0.01 | 0.01 | 0.00 | 0.00 | 0.06 |
| ('G2', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G2', 'transformer') | 0.00 | 0.03 | 0.05 | 0.03 | 0.16 |
| ('G2', 'transformer_same') | 0.02 | 0.03 | 0.04 | 0.07 | 0.20 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|
| aide_tree | 0.09 | 0.27 | 0.22 |
| attention_belief | 0.25 | 0.14 | 0.14 |
| crowd | 0.00 | 0.00 | 0.00 |
| current | 0.14 | 0.09 | 0.08 |
| dsm_box | 0.02 | 0.04 | 0.03 |
| goal_recog | 0.66 | 0.39 | 0.39 |
| goal_recog_matched | 0.66 | 0.39 | 0.39 |
| gru | 0.20 | 0.18 | 0.10 |
| gru_same | 0.27 | 0.17 | 0.12 |
| implicit_labels | 0.00 | 0.02 | 0.00 |
| insight_context | 0.29 | 0.14 | 0.15 |
| insight_generic | 0.50 | 0.00 | 0.14 |
| insight_global | 0.50 | 0.00 | 0.14 |
| markov | 0.20 | 0.14 | 0.08 |
| markov_same | 0.18 | 0.13 | 0.10 |
| predicate_relax | 0.16 | 0.21 | 0.09 |
| random | 0.00 | 0.01 | 0.02 |
| subgroup_beam | 0.00 | 0.00 | 0.11 |
| transformer | 0.20 | 0.18 | 0.09 |
| transformer_same | 0.20 | 0.17 | 0.11 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| aide_tree | 3106.00 | 0.72 | 0.33 | 0.11 | 0.28 | 0.28 | 0.16 | 1.00 |
| attention_belief | 2299.00 | 0.82 | 0.20 | 0.38 | 0.19 | 0.57 | 0.12 | 1.00 |
| crowd | 3337.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| current | 2490.00 | 0.92 | 0.08 | 1.00 | 0.07 | 1.00 | 0.06 | 1.00 |
| dsm_box | 2739.00 | 0.97 | 0.02 | 0.15 | 0.04 | 0.27 | 0.04 | 0.99 |
| goal_recog | 3337.00 | 0.46 | 0.71 | 0.30 | 0.51 | 0.70 | 0.29 | 1.00 |
| goal_recog_matched | 3337.00 | 0.42 | 0.76 | 0.29 | 0.54 | 0.68 | 0.30 | 1.00 |
| gru | 3336.00 | 0.92 | 0.08 | 0.31 | 0.09 | 0.82 | 0.08 | 1.00 |
| gru_same | 3337.00 | 0.88 | 0.13 | 0.50 | 0.12 | 0.82 | 0.10 | 1.00 |
| implicit_labels | 2925.00 | 1.00 | 0.00 | 0.34 | 0.00 | 0.34 | 0.00 | 1.00 |
| insight_context | 2299.00 | 0.84 | 0.24 | 0.34 | 0.19 | 0.57 | 0.12 | 1.00 |
| insight_generic | 3337.00 | 0.85 | 0.20 | 0.40 | 0.14 | 0.60 | 0.14 | 1.00 |
| insight_global | 3337.00 | 0.85 | 0.20 | 0.40 | 0.14 | 0.60 | 0.14 | 1.00 |
| markov | 3337.00 | 0.94 | 0.05 | 0.32 | 0.06 | 0.82 | 0.06 | 1.00 |
| markov_same | 3337.00 | 0.91 | 0.09 | 0.36 | 0.09 | 0.80 | 0.07 | 1.00 |
| predicate_relax | 2490.00 | 0.91 | 0.08 | 0.09 | 0.09 | 0.20 | 0.10 | 1.00 |
| random | 3337.00 | 0.99 | 0.01 | 0.62 | 0.01 | 0.62 | 0.01 | 0.99 |
| subgroup_beam | 3337.00 | 0.85 | 0.20 | 0.40 | 0.14 | 0.60 | 0.11 | 1.00 |
| transformer | 3337.00 | 0.92 | 0.09 | 0.46 | 0.09 | 0.83 | 0.07 | 1.00 |
| transformer_same | 3337.00 | 0.91 | 0.09 | 0.26 | 0.10 | 0.83 | 0.08 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| aide_tree | 0.04 | 0.05 | 0.91 |
| attention_belief | 0.06 | 0.35 | 0.59 |
| crowd | 0.00 | 0.78 | 0.22 |
| current | 0.06 | 0.05 | 0.89 |
| dsm_box | 0.03 | 0.33 | 0.64 |
| goal_recog | 0.12 | 0.39 | 0.48 |
| goal_recog_matched | 0.13 | 0.41 | 0.47 |
| gru | 0.02 | 0.03 | 0.95 |
| gru_same | 0.02 | 0.04 | 0.94 |
| implicit_labels | 0.00 | 0.06 | 0.94 |
| insight_context | 0.06 | 0.36 | 0.59 |
| insight_generic | 0.04 | 0.96 | 0.00 |
| insight_global | 0.04 | 0.96 | 0.00 |
| markov | 0.01 | 0.04 | 0.95 |
| markov_same | 0.02 | 0.04 | 0.94 |
| predicate_relax | 0.03 | 0.10 | 0.87 |
| random | 0.00 | 0.04 | 0.95 |
| subgroup_beam | 0.04 | 0.92 | 0.04 |
| transformer | 0.02 | 0.03 | 0.95 |
| transformer_same | 0.02 | 0.04 | 0.94 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| aide_tree | 0.25 | 119.00 | 0.32 | 1.92 | 1.34 |
| aide_tree | 0.50 | 119.00 | 0.60 | 3.90 | 2.44 |
| aide_tree | 1.00 | 119.00 | 0.69 | 4.34 | 5.96 |
| attention_belief | 0.25 | 119.00 | 0.48 | 2.84 | 0.41 |
| attention_belief | 0.50 | 119.00 | 0.81 | 4.82 | 0.93 |
| attention_belief | 1.00 | 119.00 | 0.87 | 5.57 | 2.90 |
| crowd | 0.25 | 119.00 | 0.00 | 0.00 | 11.35 |
| crowd | 0.50 | 119.00 | 0.00 | 0.00 | 11.35 |
| crowd | 1.00 | 119.00 | 0.00 | 0.00 | 11.35 |
| current | 0.25 | 119.00 | 0.67 | 4.03 | 4.33 |
| current | 0.50 | 119.00 | 0.67 | 4.03 | 4.33 |
| current | 1.00 | 119.00 | 0.67 | 4.03 | 4.33 |
| dsm_box | 0.25 | 119.00 | 0.15 | 0.74 | 2.95 |
| dsm_box | 0.50 | 119.00 | 0.32 | 1.54 | 5.22 |
| dsm_box | 1.00 | 119.00 | 0.37 | 2.26 | 7.15 |
| goal_recog | 0.25 | 119.00 | 0.54 | 3.74 | 0.17 |
| goal_recog | 0.50 | 119.00 | 0.76 | 5.79 | 0.64 |
| goal_recog | 1.00 | 119.00 | 0.85 | 6.53 | 4.82 |
| goal_recog_matched | 0.25 | 119.00 | 0.59 | 4.18 | 0.17 |
| goal_recog_matched | 0.50 | 119.00 | 0.81 | 6.09 | 1.12 |
| goal_recog_matched | 1.00 | 119.00 | 0.85 | 6.53 | 4.82 |
| gru | 0.25 | 119.00 | 0.07 | 0.41 | 0.53 |
| gru | 0.50 | 119.00 | 0.28 | 1.56 | 2.63 |
| gru | 1.00 | 119.00 | 0.39 | 3.00 | 8.35 |
| gru_same | 0.25 | 119.00 | 0.27 | 1.37 | 1.89 |
| gru_same | 0.50 | 119.00 | 0.34 | 2.33 | 2.38 |
| gru_same | 1.00 | 119.00 | 0.48 | 4.31 | 7.04 |
| implicit_labels | 0.25 | 119.00 | 0.00 | 0.00 | 8.92 |
| implicit_labels | 0.50 | 119.00 | 0.00 | 0.00 | 8.92 |
| implicit_labels | 1.00 | 119.00 | 0.02 | 0.10 | 9.97 |
| insight_context | 0.25 | 119.00 | 0.58 | 3.29 | 0.39 |
| insight_context | 0.50 | 119.00 | 0.78 | 4.75 | 1.01 |
| insight_context | 1.00 | 119.00 | 0.86 | 5.58 | 2.90 |
| insight_generic | 0.25 | 119.00 | 0.05 | 0.79 | 4.03 |
| insight_generic | 0.50 | 119.00 | 0.06 | 0.81 | 6.41 |
| insight_generic | 1.00 | 119.00 | 0.13 | 1.63 | 9.72 |
| insight_global | 0.25 | 119.00 | 0.05 | 0.79 | 4.03 |
| insight_global | 0.50 | 119.00 | 0.06 | 0.81 | 6.41 |
| insight_global | 1.00 | 119.00 | 0.13 | 1.63 | 9.72 |
| markov | 0.25 | 119.00 | 0.14 | 0.87 | 0.83 |
| markov | 0.50 | 119.00 | 0.24 | 1.40 | 2.55 |
| markov | 1.00 | 119.00 | 0.49 | 3.62 | 7.73 |
| markov_same | 0.25 | 119.00 | 0.19 | 1.40 | 1.91 |
| markov_same | 0.50 | 119.00 | 0.29 | 1.98 | 2.87 |
| markov_same | 1.00 | 119.00 | 0.48 | 3.95 | 7.40 |
| predicate_relax | 0.25 | 119.00 | 0.28 | 1.50 | 1.79 |
| predicate_relax | 0.50 | 119.00 | 0.47 | 3.13 | 2.74 |
| predicate_relax | 1.00 | 119.00 | 0.66 | 4.58 | 3.87 |
| random | 0.25 | 119.00 | 0.22 | 1.24 | 9.65 |
| random | 0.50 | 119.00 | 0.22 | 1.24 | 9.65 |
| random | 1.00 | 119.00 | 0.24 | 1.28 | 10.08 |
| subgroup_beam | 0.25 | 119.00 | 0.05 | 0.79 | 4.03 |
| subgroup_beam | 0.50 | 119.00 | 0.08 | 0.98 | 6.08 |
| subgroup_beam | 1.00 | 119.00 | 0.10 | 1.16 | 10.19 |
| transformer | 0.25 | 119.00 | 0.23 | 1.44 | 2.13 |
| transformer | 0.50 | 119.00 | 0.27 | 1.58 | 2.71 |
| transformer | 1.00 | 119.00 | 0.36 | 2.76 | 8.60 |
| transformer_same | 0.25 | 119.00 | 0.11 | 0.65 | 0.92 |
| transformer_same | 0.50 | 119.00 | 0.30 | 1.87 | 2.47 |
| transformer_same | 1.00 | 119.00 | 0.43 | 3.58 | 7.77 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  3.87       120    0.992      0.929
    G2   NaN       120    0.975      0.642

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
aide_tree             0.001
attention_belief      0.000
crowd                 1.000
current               0.000
dsm_box               0.000
goal_recog            0.365
goal_recog_matched    0.365
gru                   0.004
gru_same              0.002
implicit_labels       0.000
insight_context       0.000
insight_generic       1.000
insight_global        1.000
markov                0.002
markov_same           0.001
predicate_relax       0.000
random                0.000
subgroup_beam         1.000
transformer           0.004
transformer_same      0.001

