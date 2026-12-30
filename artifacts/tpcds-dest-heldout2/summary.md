# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- G1 beta=2.0: n=8 sessions; best trajectory gru 0.04 vs best reference crowd 0.00 (gap +0.04, p=1); signal FAIL
- G1 beta=3.0: n=141 sessions; best trajectory goal_recog 0.33 vs best reference insight_global 0.09 (gap +0.24, p=2.26e-09); signal PASS
- G1 beta=3.87: n=229 sessions; best trajectory goal_recog 0.39 vs best reference insight_global 0.13 (gap +0.26, p=1.35e-15); signal PASS
- G1 beta=4.0: n=227 sessions; best trajectory goal_recog 0.41 vs best reference insight_global 0.11 (gap +0.29, p=1.94e-16); signal PASS
- G1 beta=6.0: n=239 sessions; best trajectory goal_recog 0.33 vs best reference insight_global 0.12 (gap +0.21, p=5.7e-09); signal PASS
- G1 beta=inf: n=237 sessions; best trajectory goal_recog 0.30 vs best reference insight_global 0.12 (gap +0.17, p=1.62e-06); signal PASS
- G2: n=230 sessions; best trajectory goal_recog 0.15 vs best reference insight_global 0.13 (gap +0.02, p=0.0442); signal FAIL

hit@5, search methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.09 | 0.08 | 0.16 | 0.15 | 0.10 | 0.11 | 0.13 |
| attention_belief | 0.18 | 0.23 | 0.26 | 0.34 | 0.20 | 0.16 | 0.13 |
| crowd | 0.09 | 0.47 | 0.52 | 0.52 | 0.52 | 0.50 | 0.49 |
| current | 0.00 | 0.04 | 0.06 | 0.07 | 0.04 | 0.01 | 0.01 |
| dsm_box | 0.09 | 0.08 | 0.05 | 0.06 | 0.06 | 0.03 | 0.07 |
| goal_recog | 0.36 | 0.72 | 0.74 | 0.76 | 0.66 | 0.59 | 0.63 |
| goal_recog_matched | 0.27 | 0.72 | 0.74 | 0.77 | 0.67 | 0.57 | 0.62 |
| gru | 0.36 | 0.27 | 0.15 | 0.18 | 0.12 | 0.11 | 0.13 |
| gru_same | 0.36 | 0.27 | 0.19 | 0.19 | 0.16 | 0.15 | 0.17 |
| implicit_labels | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |
| insight_context | 0.18 | 0.22 | 0.25 | 0.33 | 0.20 | 0.16 | 0.13 |
| insight_generic | 0.36 | 0.17 | 0.13 | 0.15 | 0.16 | 0.16 | 0.15 |
| insight_global | 0.36 | 0.18 | 0.17 | 0.19 | 0.19 | 0.20 | 0.19 |
| markov | 0.18 | 0.21 | 0.11 | 0.16 | 0.10 | 0.10 | 0.11 |
| markov_same | 0.36 | 0.20 | 0.13 | 0.15 | 0.13 | 0.13 | 0.11 |
| predicate_relax | 0.09 | 0.15 | 0.12 | 0.14 | 0.11 | 0.06 | 0.12 |
| random | 0.00 | 0.01 | 0.02 | 0.02 | 0.01 | 0.02 | 0.00 |
| subgroup_beam | 0.00 | 0.12 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 |
| transformer | 0.27 | 0.26 | 0.15 | 0.19 | 0.12 | 0.11 | 0.13 |
| transformer_same | 0.18 | 0.24 | 0.13 | 0.15 | 0.11 | 0.12 | 0.16 |

hit@5, search methods, shared, 1 step before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.09 | 0.17 | 0.23 | 0.25 | 0.18 | 0.23 | 0.23 |
| attention_belief | 0.27 | 0.66 | 0.83 | 0.86 | 0.89 | 0.90 | 0.63 |
| crowd | 0.09 | 0.47 | 0.52 | 0.52 | 0.51 | 0.50 | 0.49 |
| current | 0.00 | 0.17 | 0.24 | 0.24 | 0.21 | 0.21 | 0.17 |
| dsm_box | 0.00 | 0.26 | 0.18 | 0.22 | 0.22 | 0.18 | 0.27 |
| goal_recog | 0.45 | 0.83 | 0.89 | 0.93 | 0.94 | 0.90 | 0.75 |
| goal_recog_matched | 0.27 | 0.82 | 0.89 | 0.91 | 0.94 | 0.90 | 0.77 |
| gru | 0.55 | 0.25 | 0.12 | 0.16 | 0.13 | 0.11 | 0.19 |
| gru_same | 0.36 | 0.23 | 0.17 | 0.19 | 0.17 | 0.15 | 0.25 |
| implicit_labels | 0.09 | 0.04 | 0.02 | 0.00 | 0.00 | 0.00 | 0.06 |
| insight_context | 0.27 | 0.65 | 0.81 | 0.85 | 0.88 | 0.89 | 0.63 |
| insight_generic | 0.36 | 0.17 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 |
| insight_global | 0.36 | 0.18 | 0.18 | 0.19 | 0.19 | 0.19 | 0.19 |
| markov | 0.45 | 0.15 | 0.08 | 0.12 | 0.13 | 0.08 | 0.11 |
| markov_same | 0.18 | 0.15 | 0.08 | 0.11 | 0.11 | 0.09 | 0.22 |
| predicate_relax | 0.27 | 0.26 | 0.24 | 0.28 | 0.25 | 0.25 | 0.31 |
| random | 0.00 | 0.03 | 0.06 | 0.08 | 0.06 | 0.06 | 0.04 |
| subgroup_beam | 0.00 | 0.12 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 |
| transformer | 0.45 | 0.24 | 0.12 | 0.17 | 0.14 | 0.10 | 0.18 |
| transformer_same | 0.27 | 0.20 | 0.11 | 0.13 | 0.13 | 0.11 | 0.23 |

panel P@10, all methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.43 | 0.45 | 0.60 | 0.63 | 0.60 | 0.60 | 0.47 |
| attention_belief | 0.39 | 0.52 | 0.67 | 0.68 | 0.63 | 0.64 | 0.48 |
| competing_models |  |  |  |  |  |  | 0.23 |
| crowd | 0.26 | 0.57 | 0.61 | 0.60 | 0.60 | 0.60 | 0.59 |
| current | 0.34 | 0.48 | 0.61 | 0.64 | 0.61 | 0.62 | 0.46 |
| dsm_box | 0.34 | 0.51 | 0.58 | 0.58 | 0.56 | 0.56 | 0.47 |
| frequency |  |  |  |  |  |  | 0.50 |
| goal_recog | 0.48 | 0.85 | 0.87 | 0.89 | 0.85 | 0.84 | 0.74 |
| goal_recog_matched | 0.49 | 0.84 | 0.87 | 0.89 | 0.85 | 0.85 | 0.75 |
| gru | 0.40 | 0.65 | 0.60 | 0.62 | 0.58 | 0.56 | 0.51 |
| gru_same | 0.52 | 0.63 | 0.61 | 0.63 | 0.60 | 0.57 | 0.54 |
| implicit_labels | 0.30 | 0.41 | 0.52 | 0.54 | 0.54 | 0.56 | 0.46 |
| insight_context | 0.39 | 0.52 | 0.66 | 0.68 | 0.62 | 0.63 | 0.47 |
| insight_generic | 0.45 | 0.26 | 0.24 | 0.25 | 0.25 | 0.24 | 0.23 |
| insight_global | 0.42 | 0.30 | 0.31 | 0.32 | 0.32 | 0.31 | 0.30 |
| markov | 0.49 | 0.61 | 0.59 | 0.59 | 0.53 | 0.52 | 0.49 |
| markov_same | 0.43 | 0.59 | 0.57 | 0.60 | 0.58 | 0.57 | 0.54 |
| mdi |  |  |  |  |  |  | 0.39 |
| predicate_match |  |  |  |  |  |  | 0.79 |
| predicate_relax | 0.47 | 0.57 | 0.60 | 0.62 | 0.56 | 0.59 | 0.53 |
| random | 0.30 | 0.36 | 0.45 | 0.47 | 0.47 | 0.49 | 0.27 |
| recurrence |  |  |  |  |  |  | 0.20 |
| subgroup_beam | 0.14 | 0.26 | 0.26 | 0.27 | 0.26 | 0.27 | 0.26 |
| transformer | 0.45 | 0.64 | 0.58 | 0.59 | 0.54 | 0.51 | 0.52 |
| transformer_same | 0.48 | 0.62 | 0.58 | 0.59 | 0.53 | 0.52 | 0.53 |

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.00 | 0.09 | 0.17 | 0.15 | 0.10 | 0.11 | 0.14 |
| attention_belief | 0.00 | 0.34 | 0.28 | 0.34 | 0.22 | 0.17 | 0.13 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.00 | 0.09 | 0.07 | 0.08 | 0.01 | 0.01 | 0.01 |
| dsm_box | 0.00 | 0.09 | 0.06 | 0.07 | 0.03 | 0.04 | 0.04 |
| goal_recog | 0.12 | 0.55 | 0.62 | 0.62 | 0.50 | 0.46 | 0.40 |
| goal_recog_matched | 0.12 | 0.53 | 0.62 | 0.63 | 0.51 | 0.48 | 0.43 |
| gru | 0.12 | 0.19 | 0.17 | 0.16 | 0.12 | 0.12 | 0.19 |
| gru_same | 0.00 | 0.20 | 0.18 | 0.22 | 0.16 | 0.14 | 0.19 |
| implicit_labels | 0.00 | 0.02 | 0.00 | 0.01 | 0.00 | 0.00 | 0.01 |
| insight_context | 0.00 | 0.34 | 0.28 | 0.33 | 0.21 | 0.16 | 0.13 |
| insight_generic | 0.00 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| insight_global | 0.00 | 0.09 | 0.13 | 0.11 | 0.12 | 0.12 | 0.13 |
| llm_goal |  |  | 0.83 |  |  |  | 1.00 |
| llm_log |  |  | 0.14 |  |  |  | 0.17 |
| markov | 0.00 | 0.13 | 0.12 | 0.13 | 0.10 | 0.10 | 0.10 |
| markov_same | 0.00 | 0.14 | 0.12 | 0.15 | 0.11 | 0.14 | 0.15 |
| predicate_relax | 0.12 | 0.13 | 0.16 | 0.18 | 0.08 | 0.07 | 0.13 |
| random | 0.00 | 0.03 | 0.03 | 0.03 | 0.02 | 0.03 | 0.01 |
| subgroup_beam | 0.00 | 0.08 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| transformer | 0.00 | 0.16 | 0.17 | 0.18 | 0.10 | 0.12 | 0.16 |
| transformer_same | 0.00 | 0.16 | 0.15 | 0.13 | 0.11 | 0.12 | 0.17 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.12 | 0.14 | 0.29 | 0.29 | 0.25 | 0.21 | 0.24 |
| attention_belief | 0.50 | 0.72 | 0.81 | 0.87 | 0.84 | 0.88 | 0.67 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.12 | 0.24 | 0.29 | 0.32 | 0.28 | 0.26 | 0.25 |
| dsm_box | 0.38 | 0.20 | 0.19 | 0.21 | 0.18 | 0.17 | 0.26 |
| goal_recog | 0.25 | 0.73 | 0.85 | 0.87 | 0.87 | 0.88 | 0.67 |
| goal_recog_matched | 0.38 | 0.72 | 0.85 | 0.86 | 0.87 | 0.89 | 0.73 |
| gru | 0.12 | 0.21 | 0.17 | 0.16 | 0.12 | 0.14 | 0.20 |
| gru_same | 0.00 | 0.21 | 0.21 | 0.18 | 0.13 | 0.16 | 0.26 |
| implicit_labels | 0.12 | 0.04 | 0.01 | 0.00 | 0.00 | 0.00 | 0.07 |
| insight_context | 0.50 | 0.71 | 0.81 | 0.86 | 0.84 | 0.87 | 0.66 |
| insight_generic | 0.00 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| insight_global | 0.00 | 0.09 | 0.13 | 0.11 | 0.12 | 0.12 | 0.13 |
| llm_goal |  |  | 0.79 |  |  |  | 1.00 |
| llm_log |  |  | 0.29 |  |  |  | 0.00 |
| markov | 0.12 | 0.16 | 0.12 | 0.10 | 0.09 | 0.10 | 0.10 |
| markov_same | 0.12 | 0.13 | 0.12 | 0.15 | 0.12 | 0.13 | 0.20 |
| predicate_relax | 0.12 | 0.24 | 0.29 | 0.27 | 0.30 | 0.28 | 0.32 |
| random | 0.00 | 0.07 | 0.08 | 0.07 | 0.09 | 0.07 | 0.07 |
| subgroup_beam | 0.00 | 0.08 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| transformer | 0.25 | 0.21 | 0.18 | 0.18 | 0.11 | 0.15 | 0.18 |
| transformer_same | 0.25 | 0.18 | 0.17 | 0.13 | 0.10 | 0.12 | 0.23 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.40 | 0.51 | 0.63 | 0.62 | 0.61 | 0.60 | 0.48 |
| attention_belief | 0.45 | 0.60 | 0.67 | 0.70 | 0.69 | 0.66 | 0.45 |
| competing_models |  |  |  |  |  |  | 0.26 |
| crowd | 0.36 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 |
| current | 0.47 | 0.56 | 0.64 | 0.64 | 0.65 | 0.63 | 0.43 |
| dsm_box | 0.45 | 0.58 | 0.57 | 0.57 | 0.57 | 0.58 | 0.45 |
| frequency |  |  |  |  |  |  | 0.52 |
| goal_recog | 0.46 | 0.77 | 0.85 | 0.86 | 0.82 | 0.78 | 0.61 |
| goal_recog_matched | 0.42 | 0.76 | 0.85 | 0.86 | 0.83 | 0.79 | 0.64 |
| gru | 0.56 | 0.64 | 0.62 | 0.60 | 0.57 | 0.58 | 0.54 |
| gru_same | 0.66 | 0.63 | 0.63 | 0.63 | 0.59 | 0.57 | 0.57 |
| implicit_labels | 0.38 | 0.40 | 0.52 | 0.54 | 0.56 | 0.56 | 0.46 |
| insight_context | 0.46 | 0.60 | 0.67 | 0.69 | 0.68 | 0.65 | 0.45 |
| insight_generic | 0.20 | 0.24 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 |
| insight_global | 0.21 | 0.26 | 0.27 | 0.28 | 0.27 | 0.28 | 0.28 |
| llm_goal |  |  | 0.89 |  |  |  | 1.00 |
| llm_log |  |  | 0.69 |  |  |  | 0.43 |
| markov | 0.51 | 0.61 | 0.59 | 0.59 | 0.57 | 0.53 | 0.46 |
| markov_same | 0.57 | 0.61 | 0.62 | 0.59 | 0.56 | 0.56 | 0.54 |
| mdi |  |  |  |  |  |  | 0.37 |
| predicate_match |  |  |  |  |  |  | 0.78 |
| predicate_relax | 0.56 | 0.58 | 0.65 | 0.62 | 0.58 | 0.58 | 0.59 |
| random | 0.43 | 0.42 | 0.46 | 0.48 | 0.50 | 0.47 | 0.28 |
| recurrence |  |  |  |  |  |  | 0.20 |
| subgroup_beam | 0.29 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 |
| transformer | 0.64 | 0.63 | 0.59 | 0.59 | 0.54 | 0.54 | 0.53 |
| transformer_same | 0.48 | 0.61 | 0.61 | 0.59 | 0.56 | 0.54 | 0.55 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=2.0', 'aide_tree') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'attention_belief') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('G1 beta=2.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'dsm_box') | 0.00 | 0.00 | 0.00 | 0.00 | 0.12 |
| ('G1 beta=2.0', 'goal_recog') | 0.00 | 0.00 | 0.00 | 0.12 | 0.25 |
| ('G1 beta=2.0', 'goal_recog_matched') | 0.00 | 0.00 | 0.00 | 0.12 | 0.25 |
| ('G1 beta=2.0', 'gru') | 0.00 | 0.00 | 0.00 | 0.12 | 0.25 |
| ('G1 beta=2.0', 'gru_same') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'insight_context') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('G1 beta=2.0', 'insight_generic') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'insight_global') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'markov') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('G1 beta=2.0', 'markov_same') | 0.00 | 0.00 | 0.00 | 0.00 | 0.12 |
| ('G1 beta=2.0', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.25 |
| ('G1 beta=2.0', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'subgroup_beam') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'transformer') | 0.00 | 0.00 | 0.00 | 0.12 | 0.12 |
| ('G1 beta=2.0', 'transformer_same') | 0.00 | 0.00 | 0.00 | 0.00 | 0.12 |
| ('G1 beta=3.0', 'aide_tree') | 0.01 | 0.06 | 0.07 | 0.09 | 0.16 |
| ('G1 beta=3.0', 'attention_belief') | 0.04 | 0.11 | 0.17 | 0.14 | 0.52 |
| ('G1 beta=3.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.0', 'current') | 0.01 | 0.02 | 0.08 | 0.04 | 0.18 |
| ('G1 beta=3.0', 'dsm_box') | 0.00 | 0.03 | 0.06 | 0.06 | 0.16 |
| ('G1 beta=3.0', 'goal_recog') | 0.10 | 0.27 | 0.40 | 0.43 | 0.68 |
| ('G1 beta=3.0', 'goal_recog_matched') | 0.10 | 0.24 | 0.38 | 0.43 | 0.67 |
| ('G1 beta=3.0', 'gru') | 0.06 | 0.12 | 0.11 | 0.14 | 0.18 |
| ('G1 beta=3.0', 'gru_same') | 0.04 | 0.08 | 0.09 | 0.10 | 0.16 |
| ('G1 beta=3.0', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.02 |
| ('G1 beta=3.0', 'insight_context') | 0.04 | 0.11 | 0.17 | 0.14 | 0.51 |
| ('G1 beta=3.0', 'insight_generic') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('G1 beta=3.0', 'insight_global') | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |
| ('G1 beta=3.0', 'markov') | 0.04 | 0.05 | 0.06 | 0.11 | 0.16 |
| ('G1 beta=3.0', 'markov_same') | 0.04 | 0.09 | 0.04 | 0.07 | 0.15 |
| ('G1 beta=3.0', 'predicate_relax') | 0.01 | 0.09 | 0.08 | 0.07 | 0.19 |
| ('G1 beta=3.0', 'random') | 0.00 | 0.02 | 0.01 | 0.03 | 0.07 |
| ('G1 beta=3.0', 'subgroup_beam') | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| ('G1 beta=3.0', 'transformer') | 0.07 | 0.12 | 0.11 | 0.14 | 0.18 |
| ('G1 beta=3.0', 'transformer_same') | 0.07 | 0.11 | 0.08 | 0.10 | 0.16 |
| ('G1 beta=3.87', 'aide_tree') | 0.00 | 0.04 | 0.10 | 0.17 | 0.26 |
| ('G1 beta=3.87', 'attention_belief') | 0.06 | 0.15 | 0.23 | 0.29 | 0.65 |
| ('G1 beta=3.87', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'current') | 0.00 | 0.02 | 0.05 | 0.10 | 0.22 |
| ('G1 beta=3.87', 'dsm_box') | 0.00 | 0.03 | 0.02 | 0.06 | 0.16 |
| ('G1 beta=3.87', 'goal_recog') | 0.10 | 0.30 | 0.48 | 0.64 | 0.82 |
| ('G1 beta=3.87', 'goal_recog_matched') | 0.10 | 0.30 | 0.48 | 0.64 | 0.82 |
| ('G1 beta=3.87', 'gru') | 0.05 | 0.08 | 0.09 | 0.14 | 0.15 |
| ('G1 beta=3.87', 'gru_same') | 0.04 | 0.09 | 0.09 | 0.13 | 0.18 |
| ('G1 beta=3.87', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |
| ('G1 beta=3.87', 'insight_context') | 0.06 | 0.14 | 0.22 | 0.28 | 0.65 |
| ('G1 beta=3.87', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=3.87', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'llm_goal') | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 |
| ('G1 beta=3.87', 'llm_log') | 0.01 | 0.06 | 0.12 | 0.26 | 0.26 |
| ('G1 beta=3.87', 'markov') | 0.03 | 0.05 | 0.07 | 0.10 | 0.11 |
| ('G1 beta=3.87', 'markov_same') | 0.05 | 0.07 | 0.06 | 0.10 | 0.11 |
| ('G1 beta=3.87', 'predicate_relax') | 0.00 | 0.05 | 0.09 | 0.14 | 0.25 |
| ('G1 beta=3.87', 'random') | 0.01 | 0.01 | 0.01 | 0.06 | 0.05 |
| ('G1 beta=3.87', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=3.87', 'transformer') | 0.05 | 0.07 | 0.09 | 0.13 | 0.17 |
| ('G1 beta=3.87', 'transformer_same') | 0.05 | 0.07 | 0.07 | 0.10 | 0.16 |
| ('G1 beta=4.0', 'aide_tree') | 0.00 | 0.07 | 0.09 | 0.16 | 0.24 |
| ('G1 beta=4.0', 'attention_belief') | 0.10 | 0.16 | 0.24 | 0.34 | 0.71 |
| ('G1 beta=4.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=4.0', 'current') | 0.01 | 0.03 | 0.05 | 0.08 | 0.24 |
| ('G1 beta=4.0', 'dsm_box') | 0.01 | 0.04 | 0.06 | 0.05 | 0.17 |
| ('G1 beta=4.0', 'goal_recog') | 0.15 | 0.34 | 0.49 | 0.64 | 0.83 |
| ('G1 beta=4.0', 'goal_recog_matched') | 0.17 | 0.35 | 0.51 | 0.66 | 0.83 |
| ('G1 beta=4.0', 'gru') | 0.09 | 0.08 | 0.12 | 0.14 | 0.16 |
| ('G1 beta=4.0', 'gru_same') | 0.06 | 0.06 | 0.10 | 0.11 | 0.17 |
| ('G1 beta=4.0', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=4.0', 'insight_context') | 0.10 | 0.16 | 0.23 | 0.34 | 0.70 |
| ('G1 beta=4.0', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=4.0', 'insight_global') | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |
| ('G1 beta=4.0', 'markov') | 0.04 | 0.05 | 0.10 | 0.10 | 0.11 |
| ('G1 beta=4.0', 'markov_same') | 0.06 | 0.09 | 0.13 | 0.11 | 0.14 |
| ('G1 beta=4.0', 'predicate_relax') | 0.02 | 0.04 | 0.07 | 0.14 | 0.23 |
| ('G1 beta=4.0', 'random') | 0.00 | 0.01 | 0.00 | 0.04 | 0.06 |
| ('G1 beta=4.0', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=4.0', 'transformer') | 0.08 | 0.07 | 0.12 | 0.14 | 0.19 |
| ('G1 beta=4.0', 'transformer_same') | 0.06 | 0.06 | 0.10 | 0.12 | 0.11 |
| ('G1 beta=6.0', 'aide_tree') | 0.00 | 0.05 | 0.07 | 0.13 | 0.25 |
| ('G1 beta=6.0', 'attention_belief') | 0.10 | 0.12 | 0.27 | 0.39 | 0.78 |
| ('G1 beta=6.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=6.0', 'current') | 0.00 | 0.01 | 0.05 | 0.09 | 0.26 |
| ('G1 beta=6.0', 'dsm_box') | 0.00 | 0.01 | 0.05 | 0.04 | 0.15 |
| ('G1 beta=6.0', 'goal_recog') | 0.11 | 0.25 | 0.44 | 0.63 | 0.85 |
| ('G1 beta=6.0', 'goal_recog_matched') | 0.12 | 0.24 | 0.45 | 0.62 | 0.85 |
| ('G1 beta=6.0', 'gru') | 0.07 | 0.09 | 0.07 | 0.11 | 0.11 |
| ('G1 beta=6.0', 'gru_same') | 0.05 | 0.07 | 0.07 | 0.12 | 0.12 |
| ('G1 beta=6.0', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=6.0', 'insight_context') | 0.10 | 0.12 | 0.27 | 0.38 | 0.78 |
| ('G1 beta=6.0', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=6.0', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('G1 beta=6.0', 'markov') | 0.03 | 0.06 | 0.05 | 0.09 | 0.09 |
| ('G1 beta=6.0', 'markov_same') | 0.05 | 0.08 | 0.06 | 0.10 | 0.12 |
| ('G1 beta=6.0', 'predicate_relax') | 0.00 | 0.03 | 0.08 | 0.13 | 0.28 |
| ('G1 beta=6.0', 'random') | 0.00 | 0.01 | 0.02 | 0.03 | 0.08 |
| ('G1 beta=6.0', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=6.0', 'transformer') | 0.07 | 0.09 | 0.05 | 0.10 | 0.10 |
| ('G1 beta=6.0', 'transformer_same') | 0.06 | 0.09 | 0.04 | 0.08 | 0.09 |
| ('G1 beta=inf', 'aide_tree') | 0.00 | 0.03 | 0.07 | 0.10 | 0.20 |
| ('G1 beta=inf', 'attention_belief') | 0.07 | 0.11 | 0.29 | 0.37 | 0.82 |
| ('G1 beta=inf', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=inf', 'current') | 0.00 | 0.01 | 0.05 | 0.06 | 0.23 |
| ('G1 beta=inf', 'dsm_box') | 0.00 | 0.02 | 0.02 | 0.04 | 0.15 |
| ('G1 beta=inf', 'goal_recog') | 0.07 | 0.21 | 0.46 | 0.64 | 0.88 |
| ('G1 beta=inf', 'goal_recog_matched') | 0.07 | 0.22 | 0.47 | 0.65 | 0.89 |
| ('G1 beta=inf', 'gru') | 0.09 | 0.12 | 0.08 | 0.12 | 0.14 |
| ('G1 beta=inf', 'gru_same') | 0.07 | 0.10 | 0.06 | 0.13 | 0.15 |
| ('G1 beta=inf', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=inf', 'insight_context') | 0.07 | 0.11 | 0.29 | 0.36 | 0.82 |
| ('G1 beta=inf', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=inf', 'insight_global') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('G1 beta=inf', 'markov') | 0.04 | 0.06 | 0.06 | 0.08 | 0.10 |
| ('G1 beta=inf', 'markov_same') | 0.07 | 0.09 | 0.08 | 0.14 | 0.13 |
| ('G1 beta=inf', 'predicate_relax') | 0.00 | 0.02 | 0.07 | 0.10 | 0.26 |
| ('G1 beta=inf', 'random') | 0.01 | 0.03 | 0.03 | 0.03 | 0.06 |
| ('G1 beta=inf', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=inf', 'transformer') | 0.09 | 0.12 | 0.08 | 0.12 | 0.15 |
| ('G1 beta=inf', 'transformer_same') | 0.09 | 0.12 | 0.07 | 0.10 | 0.11 |
| ('G2', 'aide_tree') | 0.00 | 0.01 | 0.04 | 0.10 | 0.16 |
| ('G2', 'attention_belief') | 0.00 | 0.01 | 0.06 | 0.10 | 0.31 |
| ('G2', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G2', 'current') | 0.00 | 0.00 | 0.01 | 0.03 | 0.07 |
| ('G2', 'dsm_box') | 0.00 | 0.00 | 0.02 | 0.04 | 0.12 |
| ('G2', 'goal_recog') | 0.01 | 0.04 | 0.14 | 0.25 | 0.45 |
| ('G2', 'goal_recog_matched') | 0.01 | 0.04 | 0.15 | 0.30 | 0.54 |
| ('G2', 'gru') | 0.01 | 0.00 | 0.03 | 0.06 | 0.15 |
| ('G2', 'gru_same') | 0.01 | 0.01 | 0.04 | 0.07 | 0.19 |
| ('G2', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.01 | 0.03 |
| ('G2', 'insight_context') | 0.00 | 0.01 | 0.06 | 0.09 | 0.30 |
| ('G2', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G2', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G2', 'llm_goal') | 0.79 | 0.79 | 0.79 | 0.79 | 0.79 |
| ('G2', 'llm_log') | 0.01 | 0.02 | 0.03 | 0.10 | 0.10 |
| ('G2', 'markov') | 0.02 | 0.01 | 0.02 | 0.04 | 0.04 |
| ('G2', 'markov_same') | 0.01 | 0.01 | 0.04 | 0.06 | 0.13 |
| ('G2', 'predicate_relax') | 0.00 | 0.02 | 0.04 | 0.08 | 0.16 |
| ('G2', 'random') | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 |
| ('G2', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G2', 'transformer') | 0.01 | 0.01 | 0.01 | 0.06 | 0.16 |
| ('G2', 'transformer_same') | 0.01 | 0.01 | 0.04 | 0.07 | 0.17 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.0, 0.2) | [0.2, 0.4) | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|---|---|
| aide_tree | 0.00 | 0.01 | 0.04 | 0.08 | 0.07 |
| attention_belief | 0.00 | 0.02 | 0.08 | 0.12 | 0.16 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.00 | 0.00 | 0.01 | 0.03 | 0.03 |
| dsm_box | 0.00 | 0.01 | 0.02 | 0.04 | 0.03 |
| goal_recog | 0.05 | 0.20 | 0.38 | 0.39 | 0.35 |
| goal_recog_matched | 0.02 | 0.17 | 0.37 | 0.38 | 0.36 |
| gru | 0.00 | 0.04 | 0.09 | 0.12 | 0.09 |
| gru_same | 0.00 | 0.04 | 0.08 | 0.11 | 0.09 |
| implicit_labels | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 |
| insight_context | 0.00 | 0.02 | 0.08 | 0.12 | 0.16 |
| insight_generic | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| insight_global | 0.13 | 0.10 | 0.12 | 0.11 | 0.12 |
| llm_goal |  |  | 1.00 | 0.85 | 0.71 |
| llm_log |  |  | 0.12 | 0.08 | 0.12 |
| markov | 0.00 | 0.03 | 0.06 | 0.08 | 0.06 |
| markov_same | 0.00 | 0.02 | 0.05 | 0.09 | 0.08 |
| predicate_relax | 0.00 | 0.03 | 0.06 | 0.06 | 0.05 |
| random | 0.00 | 0.00 | 0.01 | 0.01 | 0.01 |
| subgroup_beam | 0.10 | 0.09 | 0.08 | 0.11 | 0.09 |
| transformer | 0.00 | 0.04 | 0.09 | 0.12 | 0.09 |
| transformer_same | 0.00 | 0.03 | 0.07 | 0.09 | 0.08 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| aide_tree | 14012.00 | 0.88 | 0.13 | 0.09 | 0.14 | 0.28 | 0.09 | 1.00 |
| attention_belief | 10380.00 | 0.73 | 0.29 | 0.34 | 0.28 | 0.61 | 0.18 | 1.00 |
| crowd | 15193.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| current | 11061.00 | 0.95 | 0.06 | 1.00 | 0.04 | 1.00 | 0.04 | 1.00 |
| dsm_box | 12638.00 | 0.97 | 0.02 | 0.10 | 0.04 | 0.25 | 0.04 | 1.00 |
| goal_recog | 15193.00 | 0.39 | 0.77 | 0.21 | 0.60 | 0.58 | 0.36 | 1.00 |
| goal_recog_matched | 15193.00 | 0.36 | 0.81 | 0.15 | 0.64 | 0.47 | 0.36 | 0.92 |
| gru | 15183.00 | 0.91 | 0.09 | 0.48 | 0.11 | 0.83 | 0.08 | 1.00 |
| gru_same | 15188.00 | 0.88 | 0.14 | 0.49 | 0.12 | 0.82 | 0.09 | 1.00 |
| implicit_labels | 13339.00 | 1.00 | 0.00 | 0.40 | 0.00 | 0.40 | 0.00 | 1.00 |
| insight_context | 10380.00 | 0.73 | 0.28 | 0.32 | 0.27 | 0.64 | 0.18 | 1.00 |
| insight_generic | 15193.00 | 0.89 | 0.12 | 0.30 | 0.11 | 0.60 | 0.10 | 1.00 |
| insight_global | 15193.00 | 0.89 | 0.12 | 0.30 | 0.12 | 0.60 | 0.11 | 1.00 |
| llm_goal | 728.00 | 0.03 | 1.00 |  | 1.00 |  | 0.76 |  |
| llm_log | 728.00 | 0.88 | 0.15 |  | 0.12 |  | 0.07 |  |
| markov | 15193.00 | 0.93 | 0.07 | 0.31 | 0.08 | 0.81 | 0.06 | 1.00 |
| markov_same | 15193.00 | 0.91 | 0.10 | 0.41 | 0.09 | 0.81 | 0.07 | 1.00 |
| predicate_relax | 11061.00 | 0.90 | 0.09 | 0.07 | 0.08 | 0.18 | 0.09 | 1.00 |
| random | 15193.00 | 0.99 | 0.01 | 0.62 | 0.01 | 0.62 | 0.01 | 0.99 |
| subgroup_beam | 15193.00 | 0.90 | 0.10 | 0.30 | 0.10 | 0.60 | 0.09 | 1.00 |
| transformer | 15190.00 | 0.90 | 0.12 | 0.55 | 0.11 | 0.83 | 0.08 | 1.00 |
| transformer_same | 15180.00 | 0.91 | 0.09 | 0.26 | 0.10 | 0.83 | 0.07 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| aide_tree | 0.03 | 0.06 | 0.91 |
| attention_belief | 0.06 | 0.38 | 0.56 |
| crowd | 0.00 | 0.75 | 0.25 |
| current | 0.04 | 0.05 | 0.91 |
| dsm_box | 0.02 | 0.37 | 0.61 |
| goal_recog | 0.13 | 0.43 | 0.43 |
| goal_recog_matched | 0.13 | 0.44 | 0.43 |
| gru | 0.02 | 0.04 | 0.94 |
| gru_same | 0.02 | 0.04 | 0.94 |
| implicit_labels | 0.00 | 0.06 | 0.94 |
| insight_context | 0.06 | 0.39 | 0.55 |
| insight_generic | 0.02 | 0.62 | 0.36 |
| insight_global | 0.03 | 0.79 | 0.18 |
| llm_goal | 0.48 | 0.13 | 0.39 |
| llm_log | 0.02 | 0.09 | 0.89 |
| markov | 0.01 | 0.04 | 0.94 |
| markov_same | 0.01 | 0.05 | 0.94 |
| predicate_relax | 0.03 | 0.10 | 0.87 |
| random | 0.00 | 0.05 | 0.95 |
| subgroup_beam | 0.02 | 0.68 | 0.30 |
| transformer | 0.02 | 0.04 | 0.94 |
| transformer_same | 0.02 | 0.04 | 0.94 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| aide_tree | 0.25 | 1087.00 | 0.13 | 0.79 | 2.18 |
| aide_tree | 0.50 | 1087.00 | 0.26 | 1.50 | 4.02 |
| aide_tree | 1.00 | 1087.00 | 0.32 | 1.95 | 7.99 |
| attention_belief | 0.25 | 1087.00 | 0.41 | 2.39 | 0.58 |
| attention_belief | 0.50 | 1087.00 | 0.79 | 4.46 | 1.20 |
| attention_belief | 1.00 | 1087.00 | 0.89 | 5.27 | 3.27 |
| crowd | 0.25 | 1087.00 | 0.00 | 0.00 | 10.82 |
| crowd | 0.50 | 1087.00 | 0.00 | 0.00 | 10.82 |
| crowd | 1.00 | 1087.00 | 0.00 | 0.00 | 10.82 |
| current | 0.25 | 1087.00 | 0.33 | 1.56 | 6.31 |
| current | 0.50 | 1087.00 | 0.33 | 1.56 | 6.31 |
| current | 1.00 | 1087.00 | 0.33 | 1.56 | 6.31 |
| dsm_box | 0.25 | 1087.00 | 0.07 | 0.47 | 2.46 |
| dsm_box | 0.50 | 1087.00 | 0.18 | 1.02 | 4.70 |
| dsm_box | 1.00 | 1087.00 | 0.31 | 1.70 | 7.51 |
| goal_recog | 0.25 | 1087.00 | 0.42 | 2.94 | 0.28 |
| goal_recog | 0.50 | 1087.00 | 0.71 | 4.58 | 1.11 |
| goal_recog | 1.00 | 1087.00 | 0.88 | 5.74 | 5.08 |
| goal_recog_matched | 0.25 | 1087.00 | 0.45 | 3.04 | 0.27 |
| goal_recog_matched | 0.50 | 1087.00 | 0.79 | 4.84 | 1.18 |
| goal_recog_matched | 1.00 | 1087.00 | 0.89 | 5.78 | 5.05 |
| gru | 0.25 | 1087.00 | 0.12 | 0.82 | 1.29 |
| gru | 0.50 | 1087.00 | 0.22 | 1.68 | 3.39 |
| gru | 1.00 | 1087.00 | 0.28 | 2.37 | 8.46 |
| gru_same | 0.25 | 1087.00 | 0.21 | 1.48 | 1.90 |
| gru_same | 0.50 | 1087.00 | 0.27 | 2.02 | 3.27 |
| gru_same | 1.00 | 1087.00 | 0.34 | 2.75 | 8.07 |
| implicit_labels | 0.25 | 1087.00 | 0.00 | 0.00 | 8.60 |
| implicit_labels | 0.50 | 1087.00 | 0.00 | 0.00 | 8.60 |
| implicit_labels | 1.00 | 1087.00 | 0.02 | 0.07 | 9.69 |
| insight_context | 0.25 | 1087.00 | 0.39 | 2.06 | 0.64 |
| insight_context | 0.50 | 1087.00 | 0.79 | 4.40 | 1.26 |
| insight_context | 1.00 | 1087.00 | 0.89 | 5.25 | 3.29 |
| insight_generic | 0.25 | 1087.00 | 0.04 | 0.35 | 2.85 |
| insight_generic | 0.50 | 1087.00 | 0.07 | 0.70 | 5.80 |
| insight_generic | 1.00 | 1087.00 | 0.10 | 0.98 | 9.85 |
| insight_global | 0.25 | 1087.00 | 0.04 | 0.35 | 2.85 |
| insight_global | 0.50 | 1087.00 | 0.07 | 0.73 | 5.77 |
| insight_global | 1.00 | 1087.00 | 0.12 | 1.14 | 9.69 |
| llm_goal | 0.25 | 96.00 | 0.30 | 3.59 | 0.00 |
| llm_goal | 0.50 | 96.00 | 0.54 | 5.90 | 0.00 |
| llm_goal | 1.00 | 96.00 | 0.74 | 7.82 | 1.01 |
| llm_log | 0.25 | 96.00 | 0.21 | 1.35 | 0.86 |
| llm_log | 0.50 | 96.00 | 0.28 | 1.96 | 1.89 |
| llm_log | 1.00 | 96.00 | 0.31 | 2.04 | 3.27 |
| markov | 0.25 | 1087.00 | 0.12 | 0.93 | 1.27 |
| markov | 0.50 | 1087.00 | 0.23 | 1.65 | 3.38 |
| markov | 1.00 | 1087.00 | 0.29 | 2.18 | 8.64 |
| markov_same | 0.25 | 1087.00 | 0.18 | 1.19 | 1.94 |
| markov_same | 0.50 | 1087.00 | 0.24 | 1.64 | 3.52 |
| markov_same | 1.00 | 1087.00 | 0.32 | 2.53 | 8.29 |
| predicate_relax | 0.25 | 1087.00 | 0.17 | 1.22 | 1.64 |
| predicate_relax | 0.50 | 1087.00 | 0.27 | 1.92 | 3.08 |
| predicate_relax | 1.00 | 1087.00 | 0.42 | 2.69 | 5.33 |
| random | 0.25 | 1087.00 | 0.16 | 0.92 | 9.27 |
| random | 0.50 | 1087.00 | 0.16 | 0.92 | 9.27 |
| random | 1.00 | 1087.00 | 0.17 | 0.96 | 9.87 |
| subgroup_beam | 0.25 | 1087.00 | 0.03 | 0.29 | 2.91 |
| subgroup_beam | 0.50 | 1087.00 | 0.06 | 0.61 | 5.89 |
| subgroup_beam | 1.00 | 1087.00 | 0.09 | 0.93 | 9.89 |
| transformer | 0.25 | 1087.00 | 0.19 | 1.35 | 2.20 |
| transformer | 0.50 | 1087.00 | 0.22 | 1.68 | 3.50 |
| transformer | 1.00 | 1087.00 | 0.28 | 2.33 | 8.49 |
| transformer_same | 0.25 | 1087.00 | 0.12 | 0.89 | 1.32 |
| transformer_same | 0.50 | 1087.00 | 0.22 | 1.67 | 3.42 |
| transformer_same | 1.00 | 1087.00 | 0.28 | 2.36 | 8.46 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  0.00       480    0.000      0.027
    G1  1.00       480    0.000      0.081
    G1  2.00       480    0.040      0.250
    G1  3.00       480    0.579      0.639
    G1  3.87       480    0.935      0.924
    G1  4.00       480    0.954      0.938
    G1  6.00       480    0.998      1.000
    G1   inf       480    1.000      1.000
    G2   NaN       480    0.958      0.651

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
aide_tree             0.000
attention_belief      0.003
crowd                 0.644
current               0.000
dsm_box               0.001
goal_recog            0.273
goal_recog_matched    0.218
gru                   0.004
gru_same              0.002
implicit_labels       0.000
insight_context       0.003
insight_generic       0.900
insight_global        1.000
markov                0.002
markov_same           0.003
predicate_relax       0.000
random                0.000
subgroup_beam         0.900
transformer           0.004
transformer_same      0.002

