# TPC-DS destination benchmark

Pre-registered rule check (unique sharing, 2+ steps before arrival):

- G1 beta=2.0: n=10 sessions; best trajectory attention_belief 0.04 vs best reference insight_global 0.10 (gap -0.06, p=0.875); headroom attention_belief - predicate_relax = +0.03; signal FAIL
- G1 beta=3.0: n=128 sessions; best trajectory insight_context 0.12 vs best reference insight_global 0.16 (gap -0.05, p=0.205); headroom attention_belief - predicate_relax = +0.06; signal FAIL
- G1 beta=3.87: n=231 sessions; best trajectory attention_belief 0.14 vs best reference insight_global 0.13 (gap +0.01, p=0.000161); headroom attention_belief - predicate_relax = +0.08; signal FAIL
- G1 beta=4.0: n=229 sessions; best trajectory attention_belief 0.15 vs best reference insight_global 0.13 (gap +0.02, p=0.000364); headroom attention_belief - predicate_relax = +0.08; signal FAIL
- G1 beta=6.0: n=239 sessions; best trajectory attention_belief 0.13 vs best reference insight_global 0.13 (gap +0.00, p=0.0121); headroom attention_belief - predicate_relax = +0.08; signal FAIL
- G1 beta=inf: n=238 sessions; best trajectory attention_belief 0.12 vs best reference insight_global 0.13 (gap -0.01, p=0.101); headroom attention_belief - predicate_relax = +0.06; signal FAIL
- G2: n=230 sessions; best trajectory insight_context 0.05 vs best reference insight_global 0.13 (gap -0.08, p=0.125); headroom attention_belief - predicate_relax = +0.01; signal FAIL

hit@5, search methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.17 | 0.31 | 0.32 | 0.28 | 0.21 | 0.14 | 0.10 |
| crowd | 0.00 | 0.50 | 0.59 | 0.62 | 0.60 | 0.59 | 0.60 |
| current | 0.08 | 0.09 | 0.08 | 0.06 | 0.03 | 0.02 | 0.02 |
| implicit_labels | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| insight_context | 0.17 | 0.32 | 0.32 | 0.29 | 0.20 | 0.13 | 0.10 |
| insight_global | 0.08 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 |
| predicate_relax | 0.17 | 0.16 | 0.18 | 0.14 | 0.13 | 0.06 | 0.09 |
| random | 0.08 | 0.05 | 0.03 | 0.04 | 0.01 | 0.01 | 0.02 |

panel P@10, all methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.53 | 0.61 | 0.66 | 0.68 | 0.67 | 0.63 | 0.45 |
| competing_models |  |  |  |  |  |  | 0.25 |
| crowd | 0.31 | 0.60 | 0.66 | 0.68 | 0.66 | 0.66 | 0.67 |
| current | 0.53 | 0.58 | 0.62 | 0.64 | 0.66 | 0.61 | 0.44 |
| frequency |  |  |  |  |  |  | 0.50 |
| implicit_labels | 0.40 | 0.44 | 0.51 | 0.51 | 0.57 | 0.55 | 0.45 |
| insight_context | 0.53 | 0.61 | 0.66 | 0.67 | 0.67 | 0.63 | 0.46 |
| insight_global | 0.32 | 0.27 | 0.27 | 0.28 | 0.27 | 0.26 | 0.28 |
| mdi |  |  |  |  |  |  | 0.40 |
| predicate_match |  |  |  |  |  |  | 0.79 |
| predicate_relax | 0.73 | 0.61 | 0.60 | 0.63 | 0.59 | 0.58 | 0.51 |
| random | 0.43 | 0.44 | 0.44 | 0.49 | 0.49 | 0.45 | 0.27 |
| recurrence |  |  |  |  |  |  | 0.20 |

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.10 | 0.22 | 0.26 | 0.26 | 0.16 | 0.11 | 0.11 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.00 | 0.04 | 0.06 | 0.07 | 0.03 | 0.01 | 0.02 |
| implicit_labels | 0.00 | 0.02 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| insight_context | 0.10 | 0.23 | 0.27 | 0.27 | 0.14 | 0.09 | 0.11 |
| insight_global | 0.10 | 0.16 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| predicate_relax | 0.10 | 0.18 | 0.15 | 0.12 | 0.08 | 0.09 | 0.17 |
| random | 0.00 | 0.01 | 0.02 | 0.04 | 0.02 | 0.02 | 0.01 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.45 | 0.58 | 0.69 | 0.68 | 0.67 | 0.64 | 0.50 |
| competing_models |  |  |  |  |  |  | 0.24 |
| crowd | 0.17 | 0.18 | 0.19 | 0.20 | 0.18 | 0.20 | 0.19 |
| current | 0.43 | 0.54 | 0.63 | 0.64 | 0.65 | 0.62 | 0.47 |
| frequency |  |  |  |  |  |  | 0.51 |
| implicit_labels | 0.33 | 0.42 | 0.52 | 0.53 | 0.57 | 0.55 | 0.45 |
| insight_context | 0.46 | 0.58 | 0.68 | 0.67 | 0.65 | 0.64 | 0.50 |
| insight_global | 0.27 | 0.32 | 0.30 | 0.30 | 0.28 | 0.31 | 0.29 |
| mdi |  |  |  |  |  |  | 0.40 |
| predicate_match |  |  |  |  |  |  | 0.79 |
| predicate_relax | 0.63 | 0.64 | 0.65 | 0.61 | 0.60 | 0.58 | 0.54 |
| random | 0.37 | 0.41 | 0.49 | 0.47 | 0.50 | 0.45 | 0.29 |
| recurrence |  |  |  |  |  |  | 0.19 |
| value_profile |  |  |  |  |  |  | 0.20 |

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
attention_belief    0.001
crowd               0.664
current             0.000
implicit_labels     0.000
insight_context     0.001
insight_global      1.000
predicate_relax     0.000
random              0.000

