# TPC-DS destination benchmark

Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):

- G1 beta=2.0: n=10 sessions; best trajectory goal_recog 0.08 vs best reference insight_generic 0.10 (gap -0.02, p=0.875); signal FAIL
- G1 beta=3.0: n=128 sessions; best trajectory goal_recog 0.32 vs best reference insight_generic 0.16 (gap +0.16, p=0.000621); signal PASS
- G1 beta=3.87: n=231 sessions; best trajectory goal_recog 0.40 vs best reference insight_generic 0.13 (gap +0.27, p=5.61e-15); signal PASS
- G1 beta=4.0: n=229 sessions; best trajectory goal_recog 0.40 vs best reference insight_generic 0.13 (gap +0.27, p=1.34e-15); signal PASS
- G1 beta=6.0: n=239 sessions; best trajectory goal_recog 0.34 vs best reference insight_generic 0.13 (gap +0.22, p=1.85e-10); signal PASS
- G1 beta=inf: n=238 sessions; best trajectory goal_recog 0.29 vs best reference insight_generic 0.13 (gap +0.16, p=2.2e-05); signal PASS
- G2: n=230 sessions; best trajectory goal_recog 0.16 vs best reference insight_generic 0.13 (gap +0.03, p=0.00495); signal FAIL

hit@5, search methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.17 | 0.12 | 0.16 | 0.14 | 0.18 | 0.14 | 0.11 |
| attention_belief | 0.17 | 0.31 | 0.32 | 0.29 | 0.21 | 0.14 | 0.10 |
| crowd | 0.00 | 0.50 | 0.59 | 0.62 | 0.60 | 0.59 | 0.60 |
| current | 0.08 | 0.09 | 0.08 | 0.06 | 0.03 | 0.02 | 0.02 |
| dsm_box | 0.08 | 0.08 | 0.07 | 0.08 | 0.03 | 0.03 | 0.03 |
| goal_recog | 0.58 | 0.78 | 0.77 | 0.76 | 0.64 | 0.58 | 0.54 |
| goal_recog_matched | 0.50 | 0.78 | 0.77 | 0.77 | 0.64 | 0.57 | 0.55 |
| gru | 0.17 | 0.17 | 0.19 | 0.17 | 0.13 | 0.13 | 0.14 |
| gru_same | 0.17 | 0.18 | 0.24 | 0.16 | 0.18 | 0.16 | 0.17 |
| implicit_labels | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| insight_context | 0.17 | 0.32 | 0.32 | 0.29 | 0.20 | 0.13 | 0.10 |
| insight_generic | 0.08 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 |
| insight_global | 0.08 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 |
| markov | 0.17 | 0.10 | 0.15 | 0.13 | 0.09 | 0.09 | 0.07 |
| markov_same | 0.17 | 0.12 | 0.18 | 0.16 | 0.14 | 0.15 | 0.12 |
| predicate_relax | 0.17 | 0.16 | 0.18 | 0.14 | 0.13 | 0.06 | 0.09 |
| random | 0.08 | 0.05 | 0.03 | 0.04 | 0.01 | 0.01 | 0.02 |
| subgroup_beam | 0.08 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| transformer | 0.17 | 0.17 | 0.20 | 0.17 | 0.11 | 0.13 | 0.10 |
| transformer_same | 0.17 | 0.12 | 0.18 | 0.13 | 0.11 | 0.13 | 0.16 |

hit@5, search methods, shared, 1 step before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.14 | 0.21 | 0.26 | 0.25 | 0.31 | 0.27 | 0.23 |
| attention_belief | 0.79 | 0.76 | 0.87 | 0.88 | 0.90 | 0.91 | 0.59 |
| crowd | 0.00 | 0.50 | 0.59 | 0.62 | 0.60 | 0.60 | 0.60 |
| current | 0.29 | 0.26 | 0.24 | 0.21 | 0.27 | 0.27 | 0.18 |
| dsm_box | 0.29 | 0.24 | 0.30 | 0.19 | 0.23 | 0.20 | 0.22 |
| goal_recog | 0.64 | 0.90 | 0.92 | 0.91 | 0.93 | 0.93 | 0.69 |
| goal_recog_matched | 0.64 | 0.89 | 0.92 | 0.93 | 0.92 | 0.91 | 0.73 |
| gru | 0.21 | 0.19 | 0.18 | 0.19 | 0.13 | 0.14 | 0.19 |
| gru_same | 0.07 | 0.17 | 0.23 | 0.18 | 0.14 | 0.14 | 0.29 |
| implicit_labels | 0.14 | 0.03 | 0.01 | 0.02 | 0.00 | 0.00 | 0.05 |
| insight_context | 0.79 | 0.79 | 0.86 | 0.88 | 0.90 | 0.90 | 0.60 |
| insight_generic | 0.07 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 |
| insight_global | 0.07 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 |
| markov | 0.07 | 0.15 | 0.14 | 0.11 | 0.09 | 0.09 | 0.08 |
| markov_same | 0.29 | 0.12 | 0.15 | 0.15 | 0.09 | 0.10 | 0.23 |
| predicate_relax | 0.07 | 0.28 | 0.29 | 0.25 | 0.28 | 0.24 | 0.30 |
| random | 0.00 | 0.06 | 0.04 | 0.05 | 0.08 | 0.05 | 0.05 |
| subgroup_beam | 0.07 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| transformer | 0.21 | 0.22 | 0.20 | 0.19 | 0.13 | 0.15 | 0.18 |
| transformer_same | 0.07 | 0.14 | 0.17 | 0.14 | 0.10 | 0.12 | 0.26 |

panel P@10, all methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.48 | 0.54 | 0.58 | 0.62 | 0.63 | 0.61 | 0.49 |
| attention_belief | 0.53 | 0.61 | 0.67 | 0.69 | 0.67 | 0.64 | 0.46 |
| competing_models |  |  |  |  |  |  | 0.25 |
| crowd | 0.31 | 0.60 | 0.66 | 0.68 | 0.66 | 0.66 | 0.67 |
| current | 0.53 | 0.58 | 0.62 | 0.64 | 0.66 | 0.61 | 0.44 |
| dsm_box | 0.54 | 0.57 | 0.59 | 0.59 | 0.57 | 0.57 | 0.48 |
| frequency |  |  |  |  |  |  | 0.50 |
| goal_recog | 0.67 | 0.86 | 0.89 | 0.88 | 0.85 | 0.83 | 0.68 |
| goal_recog_matched | 0.65 | 0.85 | 0.89 | 0.89 | 0.86 | 0.83 | 0.72 |
| gru | 0.73 | 0.60 | 0.63 | 0.63 | 0.57 | 0.56 | 0.50 |
| gru_same | 0.72 | 0.64 | 0.64 | 0.64 | 0.60 | 0.57 | 0.52 |
| implicit_labels | 0.40 | 0.44 | 0.51 | 0.51 | 0.57 | 0.55 | 0.45 |
| insight_context | 0.53 | 0.61 | 0.67 | 0.68 | 0.67 | 0.64 | 0.46 |
| insight_generic | 0.33 | 0.25 | 0.26 | 0.26 | 0.26 | 0.25 | 0.26 |
| insight_global | 0.32 | 0.27 | 0.27 | 0.28 | 0.27 | 0.26 | 0.28 |
| markov | 0.71 | 0.60 | 0.62 | 0.59 | 0.54 | 0.52 | 0.46 |
| markov_same | 0.72 | 0.60 | 0.64 | 0.62 | 0.58 | 0.54 | 0.53 |
| mdi |  |  |  |  |  |  | 0.39 |
| predicate_match |  |  |  |  |  |  | 0.79 |
| predicate_relax | 0.73 | 0.61 | 0.61 | 0.63 | 0.59 | 0.58 | 0.52 |
| random | 0.43 | 0.44 | 0.44 | 0.49 | 0.49 | 0.45 | 0.27 |
| recurrence |  |  |  |  |  |  | 0.20 |
| subgroup_beam | 0.32 | 0.26 | 0.27 | 0.28 | 0.27 | 0.27 | 0.27 |
| transformer | 0.71 | 0.60 | 0.62 | 0.60 | 0.52 | 0.50 | 0.48 |
| transformer_same | 0.70 | 0.60 | 0.62 | 0.62 | 0.56 | 0.54 | 0.52 |

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.00 | 0.08 | 0.20 | 0.18 | 0.17 | 0.16 | 0.17 |
| attention_belief | 0.10 | 0.22 | 0.26 | 0.26 | 0.16 | 0.11 | 0.11 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.00 | 0.04 | 0.06 | 0.07 | 0.03 | 0.01 | 0.02 |
| dsm_box | 0.10 | 0.05 | 0.09 | 0.07 | 0.04 | 0.01 | 0.04 |
| goal_recog | 0.20 | 0.57 | 0.64 | 0.65 | 0.55 | 0.49 | 0.46 |
| goal_recog_matched | 0.20 | 0.58 | 0.64 | 0.67 | 0.55 | 0.49 | 0.47 |
| gru | 0.10 | 0.25 | 0.17 | 0.18 | 0.11 | 0.13 | 0.17 |
| gru_same | 0.20 | 0.22 | 0.22 | 0.18 | 0.17 | 0.17 | 0.18 |
| implicit_labels | 0.00 | 0.02 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| insight_context | 0.10 | 0.23 | 0.27 | 0.27 | 0.14 | 0.09 | 0.11 |
| insight_generic | 0.10 | 0.16 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| insight_global | 0.10 | 0.16 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| llm_goal |  |  | 0.81 |  |  |  |  |
| llm_log |  |  | 0.15 |  |  |  |  |
| markov | 0.00 | 0.20 | 0.16 | 0.10 | 0.08 | 0.11 | 0.11 |
| markov_same | 0.00 | 0.17 | 0.16 | 0.15 | 0.10 | 0.17 | 0.16 |
| predicate_relax | 0.10 | 0.18 | 0.15 | 0.12 | 0.08 | 0.09 | 0.17 |
| random | 0.00 | 0.01 | 0.02 | 0.04 | 0.02 | 0.02 | 0.01 |
| subgroup_beam | 0.10 | 0.16 | 0.13 | 0.13 | 0.12 | 0.12 | 0.13 |
| transformer | 0.10 | 0.23 | 0.18 | 0.17 | 0.11 | 0.13 | 0.13 |
| transformer_same | 0.00 | 0.21 | 0.16 | 0.15 | 0.10 | 0.12 | 0.18 |

hit@5, search methods, unique, 1 step before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.10 | 0.12 | 0.30 | 0.28 | 0.27 | 0.29 | 0.23 |
| attention_belief | 0.70 | 0.74 | 0.85 | 0.85 | 0.91 | 0.91 | 0.69 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.10 | 0.18 | 0.25 | 0.26 | 0.27 | 0.26 | 0.20 |
| dsm_box | 0.30 | 0.18 | 0.24 | 0.23 | 0.28 | 0.21 | 0.30 |
| goal_recog | 0.60 | 0.78 | 0.86 | 0.87 | 0.91 | 0.92 | 0.70 |
| goal_recog_matched | 0.60 | 0.77 | 0.86 | 0.90 | 0.92 | 0.94 | 0.74 |
| gru | 0.20 | 0.20 | 0.16 | 0.13 | 0.13 | 0.14 | 0.24 |
| gru_same | 0.30 | 0.19 | 0.19 | 0.20 | 0.20 | 0.16 | 0.25 |
| implicit_labels | 0.00 | 0.05 | 0.01 | 0.01 | 0.00 | 0.00 | 0.05 |
| insight_context | 0.70 | 0.74 | 0.85 | 0.85 | 0.90 | 0.89 | 0.68 |
| insight_generic | 0.10 | 0.16 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| insight_global | 0.10 | 0.16 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| llm_goal |  |  | 0.82 |  |  |  |  |
| llm_log |  |  | 0.27 |  |  |  |  |
| markov | 0.10 | 0.16 | 0.12 | 0.09 | 0.09 | 0.13 | 0.09 |
| markov_same | 0.10 | 0.12 | 0.13 | 0.13 | 0.10 | 0.11 | 0.17 |
| predicate_relax | 0.10 | 0.17 | 0.26 | 0.29 | 0.28 | 0.29 | 0.27 |
| random | 0.10 | 0.03 | 0.07 | 0.05 | 0.06 | 0.08 | 0.04 |
| subgroup_beam | 0.10 | 0.16 | 0.12 | 0.13 | 0.12 | 0.12 | 0.13 |
| transformer | 0.10 | 0.20 | 0.15 | 0.14 | 0.13 | 0.14 | 0.18 |
| transformer_same | 0.00 | 0.16 | 0.12 | 0.11 | 0.13 | 0.12 | 0.26 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| aide_tree | 0.30 | 0.54 | 0.62 | 0.60 | 0.62 | 0.59 | 0.47 |
| attention_belief | 0.45 | 0.59 | 0.69 | 0.68 | 0.67 | 0.64 | 0.50 |
| competing_models |  |  |  |  |  |  | 0.24 |
| crowd | 0.17 | 0.18 | 0.19 | 0.20 | 0.18 | 0.20 | 0.19 |
| current | 0.43 | 0.54 | 0.63 | 0.64 | 0.65 | 0.62 | 0.47 |
| dsm_box | 0.50 | 0.58 | 0.59 | 0.61 | 0.60 | 0.57 | 0.47 |
| frequency |  |  |  |  |  |  | 0.51 |
| goal_recog | 0.53 | 0.78 | 0.85 | 0.85 | 0.83 | 0.82 | 0.66 |
| goal_recog_matched | 0.44 | 0.77 | 0.85 | 0.86 | 0.83 | 0.83 | 0.69 |
| gru | 0.63 | 0.63 | 0.61 | 0.63 | 0.56 | 0.57 | 0.54 |
| gru_same | 0.60 | 0.61 | 0.63 | 0.62 | 0.59 | 0.58 | 0.55 |
| implicit_labels | 0.33 | 0.42 | 0.52 | 0.53 | 0.57 | 0.55 | 0.45 |
| insight_context | 0.46 | 0.59 | 0.68 | 0.67 | 0.65 | 0.64 | 0.50 |
| insight_generic | 0.26 | 0.32 | 0.28 | 0.31 | 0.27 | 0.31 | 0.30 |
| insight_global | 0.27 | 0.32 | 0.30 | 0.30 | 0.28 | 0.31 | 0.29 |
| llm_goal |  |  | 0.85 |  |  |  |  |
| llm_log |  |  | 0.58 |  |  |  |  |
| markov | 0.64 | 0.60 | 0.59 | 0.59 | 0.54 | 0.54 | 0.50 |
| markov_same | 0.71 | 0.57 | 0.61 | 0.61 | 0.57 | 0.58 | 0.57 |
| mdi |  |  |  |  |  |  | 0.39 |
| predicate_match |  |  |  |  |  |  | 0.79 |
| predicate_relax | 0.63 | 0.64 | 0.65 | 0.61 | 0.61 | 0.58 | 0.54 |
| random | 0.37 | 0.41 | 0.49 | 0.47 | 0.50 | 0.45 | 0.30 |
| recurrence |  |  |  |  |  |  | 0.19 |
| subgroup_beam | 0.24 | 0.33 | 0.29 | 0.30 | 0.28 | 0.30 | 0.29 |
| transformer | 0.63 | 0.61 | 0.59 | 0.62 | 0.51 | 0.53 | 0.52 |
| transformer_same | 0.58 | 0.58 | 0.60 | 0.62 | 0.54 | 0.53 | 0.55 |
| value_profile |  |  |  |  |  |  | 0.20 |

hit@5 by fraction of the trajectory observed (unique, arrived sessions):

|  | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| ('G1 beta=2.0', 'aide_tree') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'attention_belief') | 0.00 | 0.00 | 0.10 | 0.00 | 0.20 |
| ('G1 beta=2.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'current') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'dsm_box') | 0.00 | 0.00 | 0.10 | 0.00 | 0.10 |
| ('G1 beta=2.0', 'goal_recog') | 0.00 | 0.00 | 0.20 | 0.10 | 0.20 |
| ('G1 beta=2.0', 'goal_recog_matched') | 0.00 | 0.00 | 0.20 | 0.00 | 0.10 |
| ('G1 beta=2.0', 'gru') | 0.00 | 0.00 | 0.20 | 0.10 | 0.10 |
| ('G1 beta=2.0', 'gru_same') | 0.00 | 0.00 | 0.10 | 0.10 | 0.20 |
| ('G1 beta=2.0', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'insight_context') | 0.00 | 0.00 | 0.10 | 0.00 | 0.20 |
| ('G1 beta=2.0', 'insight_generic') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=2.0', 'insight_global') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=2.0', 'markov') | 0.00 | 0.00 | 0.10 | 0.00 | 0.10 |
| ('G1 beta=2.0', 'markov_same') | 0.00 | 0.00 | 0.10 | 0.00 | 0.10 |
| ('G1 beta=2.0', 'predicate_relax') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'random') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=2.0', 'subgroup_beam') | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| ('G1 beta=2.0', 'transformer') | 0.00 | 0.00 | 0.20 | 0.10 | 0.10 |
| ('G1 beta=2.0', 'transformer_same') | 0.00 | 0.00 | 0.10 | 0.00 | 0.00 |
| ('G1 beta=3.0', 'aide_tree') | 0.00 | 0.06 | 0.08 | 0.09 | 0.12 |
| ('G1 beta=3.0', 'attention_belief') | 0.04 | 0.10 | 0.13 | 0.16 | 0.42 |
| ('G1 beta=3.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.0', 'current') | 0.00 | 0.02 | 0.01 | 0.03 | 0.09 |
| ('G1 beta=3.0', 'dsm_box') | 0.01 | 0.01 | 0.03 | 0.03 | 0.09 |
| ('G1 beta=3.0', 'goal_recog') | 0.04 | 0.23 | 0.38 | 0.52 | 0.71 |
| ('G1 beta=3.0', 'goal_recog_matched') | 0.07 | 0.24 | 0.36 | 0.52 | 0.70 |
| ('G1 beta=3.0', 'gru') | 0.02 | 0.05 | 0.06 | 0.09 | 0.20 |
| ('G1 beta=3.0', 'gru_same') | 0.02 | 0.05 | 0.05 | 0.09 | 0.16 |
| ('G1 beta=3.0', 'implicit_labels') | 0.00 | 0.01 | 0.01 | 0.02 | 0.02 |
| ('G1 beta=3.0', 'insight_context') | 0.04 | 0.11 | 0.12 | 0.17 | 0.43 |
| ('G1 beta=3.0', 'insight_generic') | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 |
| ('G1 beta=3.0', 'insight_global') | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 |
| ('G1 beta=3.0', 'markov') | 0.00 | 0.03 | 0.05 | 0.08 | 0.14 |
| ('G1 beta=3.0', 'markov_same') | 0.01 | 0.03 | 0.04 | 0.08 | 0.13 |
| ('G1 beta=3.0', 'predicate_relax') | 0.00 | 0.02 | 0.04 | 0.07 | 0.12 |
| ('G1 beta=3.0', 'random') | 0.00 | 0.01 | 0.00 | 0.00 | 0.01 |
| ('G1 beta=3.0', 'subgroup_beam') | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 |
| ('G1 beta=3.0', 'transformer') | 0.02 | 0.05 | 0.07 | 0.12 | 0.21 |
| ('G1 beta=3.0', 'transformer_same') | 0.01 | 0.06 | 0.06 | 0.09 | 0.20 |
| ('G1 beta=3.87', 'aide_tree') | 0.00 | 0.04 | 0.13 | 0.18 | 0.27 |
| ('G1 beta=3.87', 'attention_belief') | 0.03 | 0.09 | 0.19 | 0.25 | 0.64 |
| ('G1 beta=3.87', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'current') | 0.00 | 0.02 | 0.06 | 0.06 | 0.18 |
| ('G1 beta=3.87', 'dsm_box') | 0.00 | 0.02 | 0.05 | 0.04 | 0.16 |
| ('G1 beta=3.87', 'goal_recog') | 0.08 | 0.27 | 0.51 | 0.65 | 0.81 |
| ('G1 beta=3.87', 'goal_recog_matched') | 0.08 | 0.27 | 0.51 | 0.65 | 0.81 |
| ('G1 beta=3.87', 'gru') | 0.06 | 0.07 | 0.10 | 0.15 | 0.15 |
| ('G1 beta=3.87', 'gru_same') | 0.05 | 0.06 | 0.11 | 0.14 | 0.18 |
| ('G1 beta=3.87', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=3.87', 'insight_context') | 0.03 | 0.09 | 0.19 | 0.25 | 0.64 |
| ('G1 beta=3.87', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=3.87', 'llm_goal') | 0.69 | 0.69 | 0.69 | 0.69 | 0.69 |
| ('G1 beta=3.87', 'llm_log') | 0.02 | 0.09 | 0.15 | 0.31 | 0.31 |
| ('G1 beta=3.87', 'markov') | 0.02 | 0.03 | 0.09 | 0.12 | 0.12 |
| ('G1 beta=3.87', 'markov_same') | 0.06 | 0.06 | 0.09 | 0.12 | 0.12 |
| ('G1 beta=3.87', 'predicate_relax') | 0.00 | 0.03 | 0.08 | 0.10 | 0.21 |
| ('G1 beta=3.87', 'random') | 0.00 | 0.00 | 0.01 | 0.01 | 0.07 |
| ('G1 beta=3.87', 'subgroup_beam') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('G1 beta=3.87', 'transformer') | 0.06 | 0.07 | 0.10 | 0.13 | 0.15 |
| ('G1 beta=3.87', 'transformer_same') | 0.06 | 0.06 | 0.09 | 0.11 | 0.13 |
| ('G1 beta=4.0', 'aide_tree') | 0.00 | 0.05 | 0.10 | 0.19 | 0.24 |
| ('G1 beta=4.0', 'attention_belief') | 0.06 | 0.10 | 0.17 | 0.30 | 0.67 |
| ('G1 beta=4.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=4.0', 'current') | 0.00 | 0.02 | 0.03 | 0.08 | 0.20 |
| ('G1 beta=4.0', 'dsm_box') | 0.00 | 0.03 | 0.03 | 0.05 | 0.16 |
| ('G1 beta=4.0', 'goal_recog') | 0.10 | 0.30 | 0.48 | 0.66 | 0.85 |
| ('G1 beta=4.0', 'goal_recog_matched') | 0.13 | 0.33 | 0.51 | 0.68 | 0.87 |
| ('G1 beta=4.0', 'gru') | 0.05 | 0.07 | 0.10 | 0.10 | 0.15 |
| ('G1 beta=4.0', 'gru_same') | 0.04 | 0.06 | 0.07 | 0.11 | 0.17 |
| ('G1 beta=4.0', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |
| ('G1 beta=4.0', 'insight_context') | 0.06 | 0.10 | 0.16 | 0.30 | 0.67 |
| ('G1 beta=4.0', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=4.0', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=4.0', 'markov') | 0.04 | 0.04 | 0.06 | 0.07 | 0.10 |
| ('G1 beta=4.0', 'markov_same') | 0.04 | 0.04 | 0.07 | 0.09 | 0.15 |
| ('G1 beta=4.0', 'predicate_relax') | 0.01 | 0.03 | 0.06 | 0.14 | 0.22 |
| ('G1 beta=4.0', 'random') | 0.00 | 0.00 | 0.00 | 0.04 | 0.04 |
| ('G1 beta=4.0', 'subgroup_beam') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=4.0', 'transformer') | 0.05 | 0.06 | 0.09 | 0.10 | 0.17 |
| ('G1 beta=4.0', 'transformer_same') | 0.04 | 0.04 | 0.08 | 0.08 | 0.12 |
| ('G1 beta=6.0', 'aide_tree') | 0.00 | 0.05 | 0.13 | 0.18 | 0.26 |
| ('G1 beta=6.0', 'attention_belief') | 0.07 | 0.12 | 0.27 | 0.31 | 0.78 |
| ('G1 beta=6.0', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=6.0', 'current') | 0.01 | 0.03 | 0.05 | 0.07 | 0.20 |
| ('G1 beta=6.0', 'dsm_box') | 0.00 | 0.03 | 0.05 | 0.06 | 0.23 |
| ('G1 beta=6.0', 'goal_recog') | 0.09 | 0.23 | 0.51 | 0.67 | 0.89 |
| ('G1 beta=6.0', 'goal_recog_matched') | 0.09 | 0.22 | 0.51 | 0.67 | 0.90 |
| ('G1 beta=6.0', 'gru') | 0.07 | 0.05 | 0.06 | 0.11 | 0.13 |
| ('G1 beta=6.0', 'gru_same') | 0.06 | 0.06 | 0.08 | 0.12 | 0.20 |
| ('G1 beta=6.0', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=6.0', 'insight_context') | 0.07 | 0.12 | 0.26 | 0.30 | 0.77 |
| ('G1 beta=6.0', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=6.0', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=6.0', 'markov') | 0.02 | 0.03 | 0.03 | 0.08 | 0.09 |
| ('G1 beta=6.0', 'markov_same') | 0.04 | 0.05 | 0.05 | 0.11 | 0.11 |
| ('G1 beta=6.0', 'predicate_relax') | 0.01 | 0.05 | 0.09 | 0.12 | 0.23 |
| ('G1 beta=6.0', 'random') | 0.01 | 0.01 | 0.01 | 0.02 | 0.05 |
| ('G1 beta=6.0', 'subgroup_beam') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('G1 beta=6.0', 'transformer') | 0.07 | 0.05 | 0.06 | 0.10 | 0.13 |
| ('G1 beta=6.0', 'transformer_same') | 0.06 | 0.05 | 0.05 | 0.08 | 0.10 |
| ('G1 beta=inf', 'aide_tree') | 0.00 | 0.03 | 0.12 | 0.16 | 0.28 |
| ('G1 beta=inf', 'attention_belief') | 0.05 | 0.09 | 0.33 | 0.38 | 0.84 |
| ('G1 beta=inf', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=inf', 'current') | 0.00 | 0.02 | 0.06 | 0.06 | 0.22 |
| ('G1 beta=inf', 'dsm_box') | 0.00 | 0.02 | 0.03 | 0.04 | 0.17 |
| ('G1 beta=inf', 'goal_recog') | 0.06 | 0.19 | 0.51 | 0.64 | 0.90 |
| ('G1 beta=inf', 'goal_recog_matched') | 0.06 | 0.19 | 0.52 | 0.66 | 0.93 |
| ('G1 beta=inf', 'gru') | 0.05 | 0.07 | 0.09 | 0.13 | 0.14 |
| ('G1 beta=inf', 'gru_same') | 0.04 | 0.05 | 0.08 | 0.15 | 0.15 |
| ('G1 beta=inf', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G1 beta=inf', 'insight_context') | 0.05 | 0.09 | 0.33 | 0.35 | 0.82 |
| ('G1 beta=inf', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=inf', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G1 beta=inf', 'markov') | 0.01 | 0.03 | 0.07 | 0.11 | 0.12 |
| ('G1 beta=inf', 'markov_same') | 0.04 | 0.05 | 0.08 | 0.13 | 0.12 |
| ('G1 beta=inf', 'predicate_relax') | 0.00 | 0.02 | 0.10 | 0.12 | 0.27 |
| ('G1 beta=inf', 'random') | 0.00 | 0.01 | 0.01 | 0.03 | 0.07 |
| ('G1 beta=inf', 'subgroup_beam') | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| ('G1 beta=inf', 'transformer') | 0.05 | 0.07 | 0.09 | 0.13 | 0.14 |
| ('G1 beta=inf', 'transformer_same') | 0.05 | 0.07 | 0.07 | 0.12 | 0.12 |
| ('G2', 'aide_tree') | 0.00 | 0.00 | 0.02 | 0.08 | 0.16 |
| ('G2', 'attention_belief') | 0.00 | 0.02 | 0.04 | 0.10 | 0.29 |
| ('G2', 'crowd') | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| ('G2', 'current') | 0.00 | 0.00 | 0.01 | 0.04 | 0.10 |
| ('G2', 'dsm_box') | 0.00 | 0.01 | 0.03 | 0.06 | 0.15 |
| ('G2', 'goal_recog') | 0.01 | 0.05 | 0.14 | 0.25 | 0.51 |
| ('G2', 'goal_recog_matched') | 0.00 | 0.05 | 0.14 | 0.30 | 0.54 |
| ('G2', 'gru') | 0.01 | 0.02 | 0.03 | 0.06 | 0.16 |
| ('G2', 'gru_same') | 0.01 | 0.04 | 0.04 | 0.07 | 0.20 |
| ('G2', 'implicit_labels') | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 |
| ('G2', 'insight_context') | 0.00 | 0.02 | 0.04 | 0.11 | 0.29 |
| ('G2', 'insight_generic') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G2', 'insight_global') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G2', 'llm_goal') | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 |
| ('G2', 'llm_log') | 0.00 | 0.03 | 0.07 | 0.14 | 0.14 |
| ('G2', 'markov') | 0.01 | 0.01 | 0.03 | 0.04 | 0.10 |
| ('G2', 'markov_same') | 0.01 | 0.03 | 0.02 | 0.06 | 0.17 |
| ('G2', 'predicate_relax') | 0.00 | 0.00 | 0.03 | 0.04 | 0.19 |
| ('G2', 'random') | 0.00 | 0.00 | 0.01 | 0.00 | 0.02 |
| ('G2', 'subgroup_beam') | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| ('G2', 'transformer') | 0.01 | 0.03 | 0.01 | 0.03 | 0.14 |
| ('G2', 'transformer_same') | 0.01 | 0.04 | 0.04 | 0.07 | 0.20 |

hit@5 by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):

| method | [0.0, 0.2) | [0.2, 0.4) | [0.4, 0.6) | [0.6, 0.8) | [0.8, 1.01) |
|---|---|---|---|---|---|
| aide_tree | 0.00 | 0.01 | 0.04 | 0.11 | 0.09 |
| attention_belief | 0.00 | 0.02 | 0.06 | 0.13 | 0.13 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.00 | 0.01 | 0.01 | 0.04 | 0.03 |
| dsm_box | 0.00 | 0.01 | 0.02 | 0.04 | 0.03 |
| goal_recog | 0.08 | 0.23 | 0.33 | 0.43 | 0.35 |
| goal_recog_matched | 0.03 | 0.18 | 0.32 | 0.43 | 0.36 |
| gru | 0.01 | 0.04 | 0.08 | 0.12 | 0.08 |
| gru_same | 0.00 | 0.04 | 0.07 | 0.10 | 0.09 |
| implicit_labels | 0.00 | 0.00 | 0.01 | 0.01 | 0.00 |
| insight_context | 0.00 | 0.02 | 0.07 | 0.13 | 0.13 |
| insight_generic | 0.13 | 0.11 | 0.11 | 0.17 | 0.12 |
| insight_global | 0.13 | 0.11 | 0.11 | 0.17 | 0.12 |
| llm_goal |  | 1.00 | 1.00 | 1.00 | 0.65 |
| llm_log |  | 0.00 | 0.17 | 0.12 | 0.14 |
| markov | 0.00 | 0.03 | 0.05 | 0.09 | 0.05 |
| markov_same | 0.00 | 0.02 | 0.03 | 0.08 | 0.08 |
| predicate_relax | 0.00 | 0.02 | 0.05 | 0.08 | 0.06 |
| random | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 |
| subgroup_beam | 0.13 | 0.12 | 0.09 | 0.13 | 0.12 |
| transformer | 0.01 | 0.04 | 0.08 | 0.12 | 0.08 |
| transformer_same | 0.00 | 0.04 | 0.06 | 0.09 | 0.07 |

Selective hit@5 and null false-destination rate by coverage (unique, >= 2 steps before arrival):

| method | n | aurc | sel_hit@25% | null_false@25% | sel_hit@50% | null_false@50% | sel_hit@100% | null_false@100% |
|---|---|---|---|---|---|---|---|---|
| aide_tree | 14420.00 | 0.84 | 0.18 | 0.07 | 0.17 | 0.25 | 0.11 | 1.00 |
| attention_belief | 10385.00 | 0.75 | 0.26 | 0.39 | 0.27 | 0.60 | 0.17 | 1.00 |
| crowd | 15676.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 |
| current | 11079.00 | 0.97 | 0.03 | 1.00 | 0.03 | 1.00 | 0.04 | 1.00 |
| dsm_box | 12742.00 | 0.97 | 0.00 | 0.09 | 0.04 | 0.27 | 0.04 | 1.00 |
| goal_recog | 15676.00 | 0.34 | 0.81 | 0.19 | 0.64 | 0.59 | 0.37 | 1.00 |
| goal_recog_matched | 15676.00 | 0.33 | 0.83 | 0.14 | 0.68 | 0.47 | 0.38 | 0.92 |
| gru | 15665.00 | 0.92 | 0.10 | 0.52 | 0.10 | 0.84 | 0.07 | 1.00 |
| gru_same | 15669.00 | 0.88 | 0.13 | 0.51 | 0.12 | 0.83 | 0.08 | 1.00 |
| implicit_labels | 13752.00 | 1.00 | 0.00 | 0.37 | 0.00 | 0.37 | 0.00 | 1.00 |
| insight_context | 10385.00 | 0.78 | 0.25 | 0.35 | 0.24 | 0.62 | 0.16 | 1.00 |
| insight_generic | 15676.00 | 0.89 | 0.11 | 0.30 | 0.12 | 0.50 | 0.13 | 1.00 |
| insight_global | 15676.00 | 0.89 | 0.11 | 0.30 | 0.12 | 0.50 | 0.13 | 1.00 |
| llm_goal | 732.00 | 0.04 | 1.00 |  | 1.00 |  | 0.73 |  |
| llm_log | 732.00 | 0.86 | 0.17 |  | 0.15 |  | 0.10 |  |
| markov | 15676.00 | 0.93 | 0.07 | 0.33 | 0.08 | 0.83 | 0.05 | 1.00 |
| markov_same | 15676.00 | 0.92 | 0.09 | 0.41 | 0.09 | 0.82 | 0.06 | 1.00 |
| predicate_relax | 11079.00 | 0.91 | 0.07 | 0.07 | 0.08 | 0.17 | 0.09 | 1.00 |
| random | 15676.00 | 0.99 | 0.01 | 0.62 | 0.01 | 0.62 | 0.01 | 1.00 |
| subgroup_beam | 15676.00 | 0.89 | 0.11 | 0.30 | 0.12 | 0.60 | 0.12 | 1.00 |
| transformer | 15674.00 | 0.92 | 0.10 | 0.57 | 0.09 | 0.84 | 0.07 | 1.00 |
| transformer_same | 15671.00 | 0.92 | 0.08 | 0.31 | 0.10 | 0.83 | 0.07 | 1.00 |

Candidate classes (unique, >= 2 steps before arrival):

| method | target | valid_non_target | invalid |
|---|---|---|---|
| aide_tree | 0.03 | 0.05 | 0.92 |
| attention_belief | 0.05 | 0.37 | 0.57 |
| crowd | 0.00 | 0.74 | 0.26 |
| current | 0.04 | 0.04 | 0.92 |
| dsm_box | 0.02 | 0.35 | 0.63 |
| goal_recog | 0.12 | 0.41 | 0.47 |
| goal_recog_matched | 0.12 | 0.42 | 0.46 |
| gru | 0.02 | 0.04 | 0.94 |
| gru_same | 0.02 | 0.04 | 0.94 |
| implicit_labels | 0.01 | 0.06 | 0.94 |
| insight_context | 0.05 | 0.38 | 0.57 |
| insight_generic | 0.03 | 0.86 | 0.10 |
| insight_global | 0.04 | 0.92 | 0.04 |
| llm_goal | 0.43 | 0.12 | 0.46 |
| llm_log | 0.02 | 0.10 | 0.88 |
| markov | 0.01 | 0.04 | 0.95 |
| markov_same | 0.01 | 0.05 | 0.94 |
| predicate_relax | 0.03 | 0.09 | 0.88 |
| random | 0.00 | 0.04 | 0.95 |
| subgroup_beam | 0.03 | 0.89 | 0.08 |
| transformer | 0.02 | 0.04 | 0.94 |
| transformer_same | 0.01 | 0.04 | 0.94 |

Post-hoc elicitation without anchoring (unique, arrived sessions):

| method | coverage | sessions | ended_early | steps_saved | wrong_shown |
|---|---|---|---|---|---|
| aide_tree | 0.25 | 1078.00 | 0.16 | 1.00 | 2.28 |
| aide_tree | 0.50 | 1078.00 | 0.30 | 1.83 | 4.25 |
| aide_tree | 1.00 | 1078.00 | 0.37 | 2.29 | 8.38 |
| attention_belief | 0.25 | 1078.00 | 0.42 | 2.50 | 0.69 |
| attention_belief | 0.50 | 1078.00 | 0.81 | 4.56 | 1.26 |
| attention_belief | 1.00 | 1078.00 | 0.92 | 5.40 | 3.51 |
| crowd | 0.25 | 1078.00 | 0.00 | 0.00 | 11.63 |
| crowd | 0.50 | 1078.00 | 0.00 | 0.00 | 11.63 |
| crowd | 1.00 | 1078.00 | 0.00 | 0.00 | 11.63 |
| current | 0.25 | 1078.00 | 0.31 | 1.71 | 6.60 |
| current | 0.50 | 1078.00 | 0.31 | 1.71 | 6.60 |
| current | 1.00 | 1078.00 | 0.31 | 1.71 | 6.60 |
| dsm_box | 0.25 | 1078.00 | 0.04 | 0.25 | 2.58 |
| dsm_box | 0.50 | 1078.00 | 0.17 | 0.93 | 4.83 |
| dsm_box | 1.00 | 1078.00 | 0.34 | 1.94 | 7.87 |
| goal_recog | 0.25 | 1078.00 | 0.47 | 3.28 | 0.27 |
| goal_recog | 0.50 | 1078.00 | 0.75 | 5.06 | 1.11 |
| goal_recog | 1.00 | 1078.00 | 0.90 | 6.08 | 5.55 |
| goal_recog_matched | 0.25 | 1078.00 | 0.49 | 3.31 | 0.28 |
| goal_recog_matched | 0.50 | 1078.00 | 0.83 | 5.34 | 1.12 |
| goal_recog_matched | 1.00 | 1078.00 | 0.92 | 6.17 | 5.46 |
| gru | 0.25 | 1078.00 | 0.13 | 0.86 | 1.61 |
| gru | 0.50 | 1078.00 | 0.23 | 1.63 | 3.89 |
| gru | 1.00 | 1078.00 | 0.28 | 2.33 | 9.30 |
| gru_same | 0.25 | 1078.00 | 0.23 | 1.52 | 2.06 |
| gru_same | 0.50 | 1078.00 | 0.29 | 2.10 | 3.76 |
| gru_same | 1.00 | 1078.00 | 0.33 | 2.67 | 8.96 |
| implicit_labels | 0.25 | 1078.00 | 0.00 | 0.01 | 9.34 |
| implicit_labels | 0.50 | 1078.00 | 0.00 | 0.01 | 9.34 |
| implicit_labels | 1.00 | 1078.00 | 0.02 | 0.19 | 10.31 |
| insight_context | 0.25 | 1078.00 | 0.39 | 2.25 | 0.72 |
| insight_context | 0.50 | 1078.00 | 0.82 | 4.53 | 1.30 |
| insight_context | 1.00 | 1078.00 | 0.92 | 5.29 | 3.59 |
| insight_generic | 0.25 | 1078.00 | 0.03 | 0.41 | 3.26 |
| insight_generic | 0.50 | 1078.00 | 0.06 | 0.77 | 5.19 |
| insight_generic | 1.00 | 1078.00 | 0.13 | 1.61 | 10.02 |
| insight_global | 0.25 | 1078.00 | 0.03 | 0.41 | 3.26 |
| insight_global | 0.50 | 1078.00 | 0.06 | 0.77 | 5.19 |
| insight_global | 1.00 | 1078.00 | 0.13 | 1.61 | 10.02 |
| llm_goal | 0.25 | 97.00 | 0.46 | 6.09 | 0.00 |
| llm_goal | 0.50 | 97.00 | 0.55 | 6.81 | 0.00 |
| llm_goal | 1.00 | 97.00 | 0.69 | 8.59 | 1.22 |
| llm_log | 0.25 | 97.00 | 0.20 | 1.93 | 0.88 |
| llm_log | 0.50 | 97.00 | 0.27 | 2.58 | 1.68 |
| llm_log | 1.00 | 97.00 | 0.34 | 2.99 | 3.19 |
| markov | 0.25 | 1078.00 | 0.14 | 1.03 | 1.51 |
| markov | 0.50 | 1078.00 | 0.24 | 1.77 | 3.67 |
| markov | 1.00 | 1078.00 | 0.29 | 2.27 | 9.36 |
| markov_same | 0.25 | 1078.00 | 0.16 | 1.16 | 2.16 |
| markov_same | 0.50 | 1078.00 | 0.25 | 1.88 | 3.94 |
| markov_same | 1.00 | 1078.00 | 0.31 | 2.48 | 9.15 |
| predicate_relax | 0.25 | 1078.00 | 0.15 | 1.03 | 1.74 |
| predicate_relax | 0.50 | 1078.00 | 0.28 | 1.86 | 3.23 |
| predicate_relax | 1.00 | 1078.00 | 0.42 | 2.58 | 5.86 |
| random | 0.25 | 1078.00 | 0.13 | 0.74 | 10.33 |
| random | 0.50 | 1078.00 | 0.13 | 0.74 | 10.33 |
| random | 1.00 | 1078.00 | 0.14 | 0.78 | 10.85 |
| subgroup_beam | 0.25 | 1078.00 | 0.03 | 0.41 | 3.26 |
| subgroup_beam | 0.50 | 1078.00 | 0.07 | 0.81 | 6.14 |
| subgroup_beam | 1.00 | 1078.00 | 0.13 | 1.47 | 10.17 |
| transformer | 0.25 | 1078.00 | 0.18 | 1.20 | 2.46 |
| transformer | 0.50 | 1078.00 | 0.23 | 1.53 | 4.04 |
| transformer | 1.00 | 1078.00 | 0.27 | 2.22 | 9.41 |
| transformer_same | 0.25 | 1078.00 | 0.13 | 0.87 | 1.54 |
| transformer_same | 0.50 | 1078.00 | 0.23 | 1.72 | 3.86 |
| transformer_same | 1.00 | 1078.00 | 0.27 | 2.22 | 9.41 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  0.00       480    0.000      0.026
    G1  1.00       480    0.000      0.077
    G1  2.00       480    0.050      0.244
    G1  3.00       480    0.569      0.635
    G1  3.87       480    0.956      0.919
    G1  4.00       480    0.962      0.933
    G1  6.00       480    0.996      0.999
    G1   inf       480    0.996      1.000
    G2   NaN       480    0.960      0.640

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
aide_tree             0.001
attention_belief      0.001
crowd                 0.664
current               0.000
dsm_box               0.000
goal_recog            0.311
goal_recog_matched    0.247
gru                   0.004
gru_same              0.002
implicit_labels       0.000
insight_context       0.001
insight_generic       1.000
insight_global        1.000
markov                0.002
markov_same           0.002
predicate_relax       0.000
random                0.000
subgroup_beam         1.000
transformer           0.004
transformer_same      0.002

