# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- G1 beta=3.87: n=113 sessions; best trajectory goal_recog 0.30 vs best reference insight_global 0.06 (gap +0.24, p=2.59e-08); signal PASS
- G2: n=118 sessions; best trajectory goal_recog 0.08 vs best reference insight_global 0.06 (gap +0.02, p=0.033); signal FAIL

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| aide_tree | 0.11 | 0.09 |
| attention_belief | 0.20 | 0.09 |
| crowd | 0.00 | 0.00 |
| current | 0.02 | 0.02 |
| dsm_box | 0.04 | 0.04 |
| goal_recog | 0.51 | 0.25 |
| goal_recog_matched | 0.51 | 0.29 |
| gru | 0.08 | 0.07 |
| gru_same | 0.10 | 0.07 |
| implicit_labels | 0.00 | 0.00 |
| insight_context | 0.19 | 0.09 |
| insight_generic | 0.00 | 0.00 |
| insight_global | 0.06 | 0.06 |
| markov | 0.05 | 0.03 |
| markov_same | 0.06 | 0.05 |
| predicate_relax | 0.07 | 0.07 |
| random | 0.00 | 0.00 |
| subgroup_beam | 0.00 | 0.00 |
| transformer | 0.08 | 0.05 |
| transformer_same | 0.08 | 0.07 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| aide_tree | 0.24 | 0.20 |
| attention_belief | 0.73 | 0.56 |
| crowd | 0.00 | 0.00 |
| current | 0.10 | 0.12 |
| dsm_box | 0.20 | 0.20 |
| goal_recog | 0.81 | 0.54 |
| goal_recog_matched | 0.81 | 0.61 |
| gru | 0.12 | 0.23 |
| gru_same | 0.19 | 0.25 |
| implicit_labels | 0.01 | 0.01 |
| insight_context | 0.66 | 0.53 |
| insight_generic | 0.00 | 0.00 |
| insight_global | 0.06 | 0.06 |
| markov | 0.05 | 0.05 |
| markov_same | 0.12 | 0.22 |
| predicate_relax | 0.15 | 0.25 |
| random | 0.05 | 0.04 |
| subgroup_beam | 0.00 | 0.00 |
| transformer | 0.12 | 0.19 |
| transformer_same | 0.12 | 0.24 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=3.87 | G2 |
|---|---|---|
| aide_tree | 0.53 | 0.51 |
| attention_belief | 0.63 | 0.48 |
| crowd | 0.20 | 0.18 |
| current | 0.62 | 0.48 |
| dsm_box | 0.56 | 0.45 |
| goal_recog | 0.79 | 0.54 |
| goal_recog_matched | 0.79 | 0.58 |
| gru | 0.56 | 0.51 |
| gru_same | 0.60 | 0.53 |
| implicit_labels | 0.50 | 0.47 |
| insight_context | 0.64 | 0.49 |
| insight_generic | 0.19 | 0.18 |
| insight_global | 0.23 | 0.22 |
| markov | 0.57 | 0.47 |
| markov_same | 0.58 | 0.52 |
| predicate_relax | 0.63 | 0.52 |
| random | 0.47 | 0.40 |
| subgroup_beam | 0.19 | 0.19 |
| transformer | 0.57 | 0.51 |
| transformer_same | 0.58 | 0.53 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=3.87', 'aide_tree') | 0.00 | 0.02 | 0.04 | 0.07 | 0.22 |
| ('G1 beta=3.87', 'attention_belief') | 0.05 | 0.08 | 0.21 | 0.12 | 0.50 |
| ('G1 beta=3.87', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'current') | 0.00 | 0.00 | 0.02 | 0.01 | 0.05 |
| ('G1 beta=3.87', 'dsm_box') | 0.00 | 0.02 | 0.04 | 0.04 | 0.16 |
| ('G1 beta=3.87', 'goal_recog') | 0.06 | 0.22 | 0.39 | 0.48 | 0.68 |
| ('G1 beta=3.87', 'goal_recog_matched') | 0.06 | 0.22 | 0.39 | 0.48 | 0.68 |
| ('G1 beta=3.87', 'gru') | 0.00 | 0.02 | 0.02 | 0.05 | 0.11 |
| ('G1 beta=3.87', 'gru_same') | 0.00 | 0.02 | 0.01 | 0.04 | 0.15 |
| ('G1 beta=3.87', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'insight_context') | 0.05 | 0.08 | 0.19 | 0.12 | 0.45 |
| ('G1 beta=3.87', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('G1 beta=3.87', 'markov') | 0.00 | 0.02 | 0.02 | 0.02 | 0.07 |
| ('G1 beta=3.87', 'markov_same') | 0.00 | 0.02 | 0.01 | 0.03 | 0.08 |
| ('G1 beta=3.87', 'predicate_relax') | 0.00 | 0.01 | 0.04 | 0.02 | 0.12 |
| ('G1 beta=3.87', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.03 |
| ('G1 beta=3.87', 'subgroup_beam') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'transformer') | 0.00 | 0.02 | 0.02 | 0.05 | 0.10 |
| ('G1 beta=3.87', 'transformer_same') | 0.01 | 0.02 | 0.03 | 0.06 | 0.09 |
| ('G2', 'aide_tree') | 0.00 | 0.00 | 0.00 | 0.01 | 0.10 |
| ('G2', 'attention_belief') | 0.00 | 0.01 | 0.00 | 0.03 | 0.20 |
| ('G2', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G2', 'current') | 0.00 | 0.00 | 0.00 | 0.01 | 0.02 |
| ('G2', 'dsm_box') | 0.00 | 0.00 | 0.00 | 0.01 | 0.09 |
| ('G2', 'goal_recog') | 0.01 | 0.02 | 0.06 | 0.11 | 0.30 |
| ('G2', 'goal_recog_matched') | 0.00 | 0.03 | 0.08 | 0.13 | 0.36 |
| ('G2', 'gru') | 0.00 | 0.00 | 0.00 | 0.02 | 0.10 |
| ('G2', 'gru_same') | 0.00 | 0.00 | 0.00 | 0.02 | 0.13 |
| ('G2', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.01 | 0.00 |
| ('G2', 'insight_context') | 0.00 | 0.01 | 0.00 | 0.03 | 0.19 |
| ('G2', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G2', 'insight_global') | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| ('G2', 'markov') | 0.00 | 0.00 | 0.00 | 0.01 | 0.03 |
| ('G2', 'markov_same') | 0.00 | 0.00 | 0.00 | 0.01 | 0.10 |
| ('G2', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.01 | 0.09 |
| ('G2', 'random') | 0.00 | 0.00 | 0.00 | 0.01 | 0.02 |
| ('G2', 'subgroup_beam') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G2', 'transformer') | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 |
| ('G2', 'transformer_same') | 0.00 | 0.00 | 0.00 | 0.02 | 0.13 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.2, 0.4) | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|---|
| aide_tree | 0.00 | 0.02 | 0.02 | 0.05 |
| attention_belief | 0.00 | 0.11 | 0.09 | 0.11 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.00 | 0.00 | 0.01 | 0.01 |
| dsm_box | 0.00 | 0.02 | 0.03 | 0.01 |
| goal_recog | 0.00 | 0.31 | 0.44 | 0.30 |
| goal_recog_matched | 0.00 | 0.31 | 0.44 | 0.30 |
| gru | 0.00 | 0.06 | 0.06 | 0.03 |
| gru_same | 0.00 | 0.07 | 0.05 | 0.03 |
| implicit_labels | 0.00 | 0.00 | 0.00 | 0.00 |
| insight_context | 0.00 | 0.10 | 0.08 | 0.11 |
| insight_generic | 0.00 | 0.00 | 0.00 | 0.00 |
| insight_global | 0.00 | 0.00 | 0.09 | 0.06 |
| markov | 0.00 | 0.04 | 0.05 | 0.02 |
| markov_same | 0.00 | 0.02 | 0.03 | 0.02 |
| predicate_relax | 0.00 | 0.04 | 0.06 | 0.02 |
| random | 0.00 | 0.00 | 0.00 | 0.00 |
| subgroup_beam | 0.00 | 0.00 | 0.00 | 0.00 |
| transformer | 0.00 | 0.06 | 0.04 | 0.03 |
| transformer_same | 0.00 | 0.05 | 0.03 | 0.03 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| aide_tree | 3375.00 | 0.96 | 0.06 | 0.11 | 0.05 | 0.28 | 0.03 | 1.00 |
| attention_belief | 2466.00 | 0.92 | 0.07 | 0.41 | 0.09 | 0.64 | 0.08 | 1.00 |
| crowd | 3590.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| current | 2729.00 | 0.99 | 0.01 | 1.00 | 0.01 | 1.00 | 0.01 | 1.00 |
| dsm_box | 2971.00 | 0.99 | 0.00 | 0.17 | 0.01 | 0.30 | 0.02 | 1.00 |
| goal_recog | 3590.00 | 0.61 | 0.53 | 0.39 | 0.34 | 0.69 | 0.18 | 1.00 |
| goal_recog_matched | 3590.00 | 0.58 | 0.56 | 0.36 | 0.37 | 0.70 | 0.19 | 1.00 |
| gru | 3582.00 | 0.97 | 0.03 | 0.28 | 0.04 | 0.79 | 0.03 | 1.00 |
| gru_same | 3590.00 | 0.96 | 0.04 | 0.49 | 0.04 | 0.80 | 0.03 | 1.00 |
| implicit_labels | 3124.00 | 1.00 | 0.00 | 0.33 | 0.00 | 0.33 | 0.00 | 1.00 |
| insight_context | 2466.00 | 0.92 | 0.07 | 0.36 | 0.09 | 0.66 | 0.08 | 1.00 |
| insight_generic | 3590.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| insight_global | 3590.00 | 0.93 | 0.08 | 0.40 | 0.07 | 0.60 | 0.05 | 1.00 |
| markov | 3590.00 | 0.98 | 0.02 | 0.32 | 0.02 | 0.70 | 0.01 | 1.00 |
| markov_same | 3590.00 | 0.98 | 0.02 | 0.34 | 0.02 | 0.77 | 0.02 | 1.00 |
| predicate_relax | 2729.00 | 0.97 | 0.03 | 0.09 | 0.03 | 0.20 | 0.03 | 1.00 |
| random | 3590.00 | 1.00 | 0.00 | 0.62 | 0.00 | 0.62 | 0.00 | 0.99 |
| subgroup_beam | 3590.00 | 1.00 | 0.00 | 0.40 | 0.00 | 0.60 | 0.00 | 1.00 |
| transformer | 3588.00 | 0.97 | 0.03 | 0.42 | 0.03 | 0.80 | 0.02 | 1.00 |
| transformer_same | 3590.00 | 0.97 | 0.03 | 0.26 | 0.03 | 0.81 | 0.03 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| aide_tree | 0.01 | 0.05 | 0.94 |
| attention_belief | 0.02 | 0.36 | 0.62 |
| crowd | 0.00 | 0.89 | 0.11 |
| current | 0.01 | 0.04 | 0.95 |
| dsm_box | 0.01 | 0.33 | 0.67 |
| goal_recog | 0.04 | 0.38 | 0.58 |
| goal_recog_matched | 0.04 | 0.39 | 0.56 |
| gru | 0.01 | 0.03 | 0.96 |
| gru_same | 0.01 | 0.03 | 0.96 |
| implicit_labels | 0.00 | 0.07 | 0.93 |
| insight_context | 0.02 | 0.35 | 0.63 |
| insight_generic | 0.00 | 0.00 | 1.00 |
| insight_global | 0.01 | 0.27 | 0.72 |
| markov | 0.00 | 0.03 | 0.96 |
| markov_same | 0.00 | 0.03 | 0.96 |
| predicate_relax | 0.01 | 0.09 | 0.91 |
| random | 0.00 | 0.03 | 0.97 |
| subgroup_beam | 0.00 | 0.00 | 1.00 |
| transformer | 0.01 | 0.04 | 0.96 |
| transformer_same | 0.01 | 0.03 | 0.96 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| aide_tree | 0.25 | 113.00 | 0.12 | 0.57 | 3.87 |
| aide_tree | 0.50 | 113.00 | 0.29 | 1.00 | 6.77 |
| aide_tree | 1.00 | 113.00 | 0.33 | 1.33 | 10.79 |
| attention_belief | 0.25 | 113.00 | 0.25 | 1.56 | 1.26 |
| attention_belief | 0.50 | 113.00 | 0.52 | 3.12 | 2.13 |
| attention_belief | 1.00 | 113.00 | 0.81 | 4.85 | 4.69 |
| crowd | 0.25 | 113.00 | 0.00 | 0.00 | 13.13 |
| crowd | 0.50 | 113.00 | 0.00 | 0.00 | 13.13 |
| crowd | 1.00 | 113.00 | 0.00 | 0.00 | 13.13 |
| current | 0.25 | 113.00 | 0.13 | 0.61 | 8.43 |
| current | 0.50 | 113.00 | 0.13 | 0.61 | 8.43 |
| current | 1.00 | 113.00 | 0.13 | 0.61 | 8.43 |
| dsm_box | 0.25 | 113.00 | 0.04 | 0.29 | 3.75 |
| dsm_box | 0.50 | 113.00 | 0.16 | 0.87 | 6.08 |
| dsm_box | 1.00 | 113.00 | 0.32 | 1.53 | 9.21 |
| goal_recog | 0.25 | 113.00 | 0.72 | 3.78 | 0.47 |
| goal_recog | 0.50 | 113.00 | 0.81 | 5.01 | 2.22 |
| goal_recog | 1.00 | 113.00 | 0.85 | 5.41 | 7.73 |
| goal_recog_matched | 0.25 | 113.00 | 0.73 | 3.97 | 0.60 |
| goal_recog_matched | 0.50 | 113.00 | 0.85 | 5.35 | 2.98 |
| goal_recog_matched | 1.00 | 113.00 | 0.85 | 5.41 | 7.73 |
| gru | 0.25 | 113.00 | 0.05 | 0.35 | 0.64 |
| gru | 0.50 | 113.00 | 0.19 | 1.34 | 3.52 |
| gru | 1.00 | 113.00 | 0.20 | 1.57 | 11.57 |
| gru_same | 0.25 | 113.00 | 0.17 | 0.54 | 2.47 |
| gru_same | 0.50 | 113.00 | 0.29 | 1.46 | 3.56 |
| gru_same | 1.00 | 113.00 | 0.30 | 1.65 | 11.49 |
| implicit_labels | 0.25 | 113.00 | 0.00 | 0.00 | 10.39 |
| implicit_labels | 0.50 | 113.00 | 0.00 | 0.00 | 10.39 |
| implicit_labels | 1.00 | 113.00 | 0.02 | 0.04 | 11.76 |
| insight_context | 0.25 | 113.00 | 0.20 | 1.50 | 1.41 |
| insight_context | 0.50 | 113.00 | 0.46 | 2.92 | 2.26 |
| insight_context | 1.00 | 113.00 | 0.75 | 4.59 | 4.92 |
| insight_generic | 0.25 | 113.00 | 0.00 | 0.00 | 13.13 |
| insight_generic | 0.50 | 113.00 | 0.00 | 0.00 | 13.13 |
| insight_generic | 1.00 | 113.00 | 0.00 | 0.00 | 13.13 |
| insight_global | 0.25 | 113.00 | 0.04 | 0.42 | 4.36 |
| insight_global | 0.50 | 113.00 | 0.04 | 0.46 | 6.88 |
| insight_global | 1.00 | 113.00 | 0.06 | 0.67 | 12.46 |
| markov | 0.25 | 113.00 | 0.05 | 0.54 | 1.21 |
| markov | 0.50 | 113.00 | 0.12 | 0.85 | 3.51 |
| markov | 1.00 | 113.00 | 0.15 | 1.15 | 11.98 |
| markov_same | 0.25 | 113.00 | 0.08 | 0.57 | 2.65 |
| markov_same | 0.50 | 113.00 | 0.18 | 0.89 | 4.50 |
| markov_same | 1.00 | 113.00 | 0.20 | 1.34 | 11.80 |
| predicate_relax | 0.25 | 113.00 | 0.14 | 1.37 | 2.32 |
| predicate_relax | 0.50 | 113.00 | 0.25 | 1.66 | 4.29 |
| predicate_relax | 1.00 | 113.00 | 0.34 | 2.05 | 7.23 |
| random | 0.25 | 113.00 | 0.06 | 0.09 | 12.53 |
| random | 0.50 | 113.00 | 0.06 | 0.09 | 12.53 |
| random | 1.00 | 113.00 | 0.06 | 0.09 | 13.04 |
| subgroup_beam | 0.25 | 113.00 | 0.00 | 0.00 | 4.80 |
| subgroup_beam | 0.50 | 113.00 | 0.00 | 0.00 | 7.92 |
| subgroup_beam | 1.00 | 113.00 | 0.00 | 0.00 | 13.13 |
| transformer | 0.25 | 113.00 | 0.17 | 1.26 | 2.87 |
| transformer | 0.50 | 113.00 | 0.19 | 1.31 | 3.91 |
| transformer | 1.00 | 113.00 | 0.20 | 1.53 | 11.60 |
| transformer_same | 0.25 | 113.00 | 0.06 | 0.53 | 1.26 |
| transformer_same | 0.50 | 113.00 | 0.18 | 1.43 | 3.49 |
| transformer_same | 1.00 | 113.00 | 0.22 | 1.74 | 11.39 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  3.87       120    0.942      0.905
    G2   NaN       120    0.983      0.644

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
aide_tree             0.000
attention_belief      0.002
crowd                 1.000
current               0.000
dsm_box               0.002
goal_recog            0.274
goal_recog_matched    0.274
gru                   0.000
gru_same              0.000
implicit_labels       0.001
insight_context       0.002
insight_generic       0.000
insight_global        1.000
markov                0.000
markov_same           0.000
predicate_relax       0.000
random                0.000
subgroup_beam         0.000
transformer           0.000
transformer_same      0.000

