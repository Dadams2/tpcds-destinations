# TPC-DS destination benchmark

Pre-registered rule check (unique sharing, 2+ steps before arrival):

- G1 beta=2.0: n=7 sessions; best trajectory insight_context 0.03 vs best reference current 0.01 (gap +0.02, p=1); headroom attention_belief - predicate_relax = +0.00; signal FAIL
- G1 beta=3.0: n=124 sessions; best trajectory insight_context 0.12 vs best reference insight_global 0.11 (gap +0.00, p=0.00111); headroom attention_belief - predicate_relax = +0.07; signal FAIL
- G1 beta=3.87: n=231 sessions; best trajectory attention_belief 0.17 vs best reference insight_global 0.12 (gap +0.05, p=2.24e-05); headroom attention_belief - predicate_relax = +0.10; signal FAIL
- G1 beta=4.0: n=221 sessions; best trajectory attention_belief 0.14 vs best reference insight_global 0.12 (gap +0.02, p=0.000221); headroom attention_belief - predicate_relax = +0.08; signal FAIL
- G1 beta=6.0: n=240 sessions; best trajectory attention_belief 0.11 vs best reference insight_global 0.12 (gap -0.01, p=0.0967); headroom attention_belief - predicate_relax = +0.06; signal FAIL
- G1 beta=inf: n=239 sessions; best trajectory attention_belief 0.11 vs best reference insight_global 0.12 (gap -0.01, p=0.274); headroom attention_belief - predicate_relax = +0.07; signal FAIL
- G2: n=234 sessions; best trajectory insight_context 0.05 vs best reference insight_global 0.12 (gap -0.06, p=0.08); headroom attention_belief - predicate_relax = +0.01; signal FAIL

hit@5, search methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.33 | 0.27 | 0.22 | 0.23 | 0.14 | 0.11 | 0.10 |
| crowd | 0.00 | 0.43 | 0.51 | 0.53 | 0.55 | 0.54 | 0.50 |
| current | 0.00 | 0.08 | 0.06 | 0.08 | 0.03 | 0.01 | 0.00 |
| implicit_labels | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |
| insight_context | 0.17 | 0.27 | 0.21 | 0.23 | 0.14 | 0.11 | 0.10 |
| insight_global | 0.33 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.14 |
| predicate_relax | 0.33 | 0.16 | 0.14 | 0.09 | 0.09 | 0.08 | 0.12 |
| random | 0.00 | 0.02 | 0.02 | 0.01 | 0.01 | 0.03 | 0.00 |

panel P@10, all methods, shared, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.55 | 0.61 | 0.65 | 0.66 | 0.65 | 0.65 | 0.44 |
| competing_models |  |  |  |  |  |  | 0.23 |
| crowd | 0.15 | 0.54 | 0.61 | 0.62 | 0.63 | 0.62 | 0.58 |
| current | 0.52 | 0.58 | 0.62 | 0.63 | 0.63 | 0.65 | 0.43 |
| frequency |  |  |  |  |  |  | 0.51 |
| implicit_labels | 0.35 | 0.49 | 0.51 | 0.51 | 0.57 | 0.58 | 0.45 |
| insight_context | 0.53 | 0.61 | 0.65 | 0.65 | 0.64 | 0.64 | 0.44 |
| insight_global | 0.38 | 0.27 | 0.27 | 0.27 | 0.28 | 0.27 | 0.27 |
| mdi |  |  |  |  |  |  | 0.41 |
| predicate_match |  |  |  |  |  |  | 0.78 |
| predicate_relax | 0.60 | 0.63 | 0.65 | 0.61 | 0.58 | 0.59 | 0.55 |
| random | 0.42 | 0.44 | 0.44 | 0.47 | 0.49 | 0.46 | 0.27 |
| recurrence |  |  |  |  |  |  | 0.19 |

hit@5, search methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.14 | 0.29 | 0.31 | 0.24 | 0.12 | 0.11 | 0.11 |
| crowd | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| current | 0.14 | 0.07 | 0.09 | 0.07 | 0.01 | 0.00 | 0.02 |
| implicit_labels | 0.00 | 0.02 | 0.00 | 0.01 | 0.00 | 0.00 | 0.01 |
| insight_context | 0.14 | 0.30 | 0.32 | 0.24 | 0.12 | 0.11 | 0.11 |
| insight_global | 0.00 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| predicate_relax | 0.14 | 0.08 | 0.16 | 0.10 | 0.08 | 0.06 | 0.13 |
| random | 0.14 | 0.01 | 0.04 | 0.01 | 0.02 | 0.01 | 0.00 |

panel P@10, all methods, unique, 2 steps before arrival:

| method | G1 beta=2.0 | G1 beta=3.0 | G1 beta=3.87 | G1 beta=4.0 | G1 beta=6.0 | G1 beta=inf | G2 |
|---|---|---|---|---|---|---|---|
| attention_belief | 0.51 | 0.60 | 0.68 | 0.65 | 0.65 | 0.66 | 0.46 |
| competing_models |  |  |  |  |  |  | 0.23 |
| crowd | 0.23 | 0.20 | 0.19 | 0.18 | 0.18 | 0.18 | 0.19 |
| current | 0.51 | 0.57 | 0.65 | 0.63 | 0.64 | 0.64 | 0.44 |
| frequency |  |  |  |  |  |  | 0.50 |
| implicit_labels | 0.37 | 0.43 | 0.54 | 0.52 | 0.56 | 0.56 | 0.47 |
| insight_context | 0.51 | 0.60 | 0.68 | 0.65 | 0.65 | 0.65 | 0.46 |
| insight_global | 0.27 | 0.29 | 0.28 | 0.28 | 0.27 | 0.27 | 0.28 |
| mdi |  |  |  |  |  |  | 0.38 |
| predicate_match |  |  |  |  |  |  | 0.79 |
| predicate_relax | 0.60 | 0.60 | 0.64 | 0.60 | 0.58 | 0.59 | 0.54 |
| random | 0.46 | 0.43 | 0.49 | 0.44 | 0.50 | 0.46 | 0.29 |
| recurrence |  |  |  |  |  |  | 0.20 |

Arrival rate and realised directedness by generator (per session, null sessions excluded):

family  beta  sessions  arrived  improving
    G1  0.00       480    0.000      0.026
    G1  1.00       480    0.000      0.078
    G1  2.00       480    0.027      0.238
    G1  3.00       480    0.525      0.640
    G1  3.87       480    0.942      0.919
    G1  4.00       480    0.938      0.930
    G1  6.00       480    1.000      1.000
    G1   inf       480    1.000      1.000
    G2   NaN       480    0.946      0.649

Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:

method
attention_belief    0.001
crowd               0.628
current             0.000
implicit_labels     0.000
insight_context     0.001
insight_global      1.000
predicate_relax     0.000
random              0.000

