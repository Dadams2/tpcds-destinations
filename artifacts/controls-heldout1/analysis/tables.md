# Controls: tables from `artifacts/controls-heldout1/sweep`

Seeds 230-239 (10). Slice: unique sessions that arrive, one or more actions observed, two or more steps before arrival. Intervals are 95%.

## Sessions

| setting | sessions | arrived | arrival_rate | eligible_sessions | eligible_prefixes | prefixes_per_session | arrival_step | steps | improving | improving_eligible | eligible_per_seed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | 240 | 221 | 0.921 | 221 | 2661 | 12.04 | 14.04 | 16.10 | 0.906 | 0.916 | 19 21 22 24 23 24 24 22 21 21 |
| GR | 240 | 228 | 0.950 | 226 | 1571 | 6.95 | 8.89 | 10.45 | 0.934 | 0.976 | 23 22 23 21 20 22 23 24 24 24 |

`improving` is the share of filter and relax moves that reduce the predicate mismatch (`run._improving_share`), over all sessions with a destination and over the eligible ones.

## hit@5

| setting | method | n | hit5 | session_lo | session_hi | seed_lo | seed_hi | seed_min | seed_max |
|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | 221 | 0.404 | 0.361 | 0.450 | 0.369 | 0.452 | 0.330 | 0.611 |
| G1 beta=3.87 | goal_recog_matched | 221 | 0.404 | 0.361 | 0.450 | 0.369 | 0.452 | 0.330 | 0.611 |
| G1 beta=3.87 | pool_overlap | 221 | 0.353 | 0.309 | 0.400 | 0.315 | 0.402 | 0.273 | 0.556 |
| G1 beta=3.87 | pool_overlap@count:0 | 221 | 0.178 | 0.149 | 0.209 | 0.162 | 0.194 | 0.137 | 0.215 |
| G1 beta=3.87 | attention_belief | 221 | 0.167 | 0.141 | 0.195 | 0.153 | 0.181 | 0.128 | 0.197 |
| G1 beta=3.87 | insight_generic | 221 | 0.100 | 0.063 | 0.140 | 0.059 | 0.142 | 0.000 | 0.208 |
| G1 beta=3.87 | insight_global | 221 | 0.131 | 0.090 | 0.176 | 0.105 | 0.158 | 0.053 | 0.208 |
| GR | goal_recog | 226 | 0.352 | 0.300 | 0.401 | 0.279 | 0.423 | 0.184 | 0.611 |
| GR | goal_recog_matched | 226 | 0.309 | 0.261 | 0.360 | 0.241 | 0.379 | 0.146 | 0.549 |
| GR | pool_overlap | 226 | 0.348 | 0.296 | 0.398 | 0.284 | 0.413 | 0.187 | 0.581 |
| GR | pool_overlap@count:0 | 226 | 0.224 | 0.183 | 0.268 | 0.161 | 0.288 | 0.077 | 0.452 |
| GR | attention_belief | 226 | 0.186 | 0.153 | 0.221 | 0.138 | 0.238 | 0.077 | 0.366 |
| GR | insight_generic | 226 | 0.102 | 0.066 | 0.146 | 0.065 | 0.141 | 0.000 | 0.227 |
| GR | insight_global | 226 | 0.128 | 0.088 | 0.173 | 0.106 | 0.156 | 0.087 | 0.227 |

## Paired differences (a - b, over sessions)

| setting | a | b | n | mean_a | mean_b | diff | wilcoxon_p | session_lo | session_hi | seed_lo | seed_hi | seeds_positive | seeds_negative | seed_min | seed_max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | pool_overlap | 221 | 0.404 | 0.353 | +0.050 | 7.5e-06 | +0.029 | +0.075 | +0.030 | +0.072 | 9 | 1 | -0.012 | +0.104 |
| G1 beta=3.87 | pool_overlap | insight_generic | 221 | 0.353 | 0.100 | +0.254 | 4.6e-15 | +0.202 | +0.307 | +0.187 | +0.329 | 10 | 0 | +0.129 | +0.504 |
| G1 beta=3.87 | pool_overlap | insight_global | 221 | 0.353 | 0.131 | +0.222 | 2.8e-11 | +0.162 | +0.281 | +0.168 | +0.290 | 10 | 0 | +0.129 | +0.504 |
| G1 beta=3.87 | pool_overlap | attention_belief | 221 | 0.353 | 0.167 | +0.186 | 2e-19 | +0.153 | +0.222 | +0.151 | +0.231 | 10 | 0 | +0.108 | +0.361 |
| G1 beta=3.87 | goal_recog | insight_generic | 221 | 0.404 | 0.100 | +0.304 | 3.1e-19 | +0.252 | +0.358 | +0.243 | +0.373 | 10 | 0 | +0.162 | +0.558 |
| G1 beta=3.87 | goal_recog | insight_global | 221 | 0.404 | 0.131 | +0.272 | 8.2e-15 | +0.213 | +0.330 | +0.223 | +0.339 | 10 | 0 | +0.162 | +0.558 |
| G1 beta=3.87 | goal_recog | goal_recog_matched | 221 | 0.404 | 0.404 | +0.000 | 1 | +0.000 | +0.000 | +0.000 | +0.000 | 0 | 0 | +0.000 | +0.000 |
| G1 beta=3.87 | pool_overlap | pool_overlap@count:0 | 221 | 0.353 | 0.178 | +0.175 | 7.9e-19 | +0.142 | +0.209 | +0.139 | +0.223 | 10 | 0 | +0.085 | +0.361 |
| G1 beta=3.87 | pool_overlap@count:0 | insight_generic | 221 | 0.178 | 0.100 | +0.079 | 8e-07 | +0.030 | +0.126 | +0.025 | +0.129 | 8 | 2 | -0.071 | +0.215 |
| GR | goal_recog | insight_generic | 226 | 0.352 | 0.102 | +0.251 | 1.2e-10 | +0.187 | +0.311 | +0.164 | +0.331 | 10 | 0 | +0.017 | +0.486 |
| GR | goal_recog | insight_global | 226 | 0.352 | 0.128 | +0.224 | 1.4e-08 | +0.157 | +0.287 | +0.143 | +0.303 | 10 | 0 | +0.017 | +0.486 |
| GR | goal_recog | pool_overlap | 226 | 0.352 | 0.348 | +0.004 | 0.52 | -0.021 | +0.029 | -0.012 | +0.018 | 6 | 3 | -0.041 | +0.043 |
| GR | pool_overlap | insight_generic | 226 | 0.348 | 0.102 | +0.247 | 1.9e-09 | +0.181 | +0.309 | +0.167 | +0.320 | 10 | 0 | +0.020 | +0.456 |
| GR | pool_overlap | insight_global | 226 | 0.348 | 0.128 | +0.220 | 1.5e-07 | +0.152 | +0.284 | +0.146 | +0.291 | 10 | 0 | +0.020 | +0.456 |
| GR | goal_recog | attention_belief | 226 | 0.352 | 0.186 | +0.166 | 7e-15 | +0.130 | +0.202 | +0.137 | +0.195 | 10 | 0 | +0.087 | +0.246 |
| GR | goal_recog | goal_recog_matched | 226 | 0.352 | 0.309 | +0.043 | 0.016 | +0.007 | +0.078 | +0.004 | +0.081 | 8 | 2 | -0.077 | +0.163 |
| GR | pool_overlap | pool_overlap@count:0 | 226 | 0.348 | 0.224 | +0.124 | 3.5e-13 | +0.094 | +0.154 | +0.093 | +0.153 | 10 | 0 | +0.025 | +0.198 |

## Per-seed differences

| setting | a | b | s230 | s231 | s232 | s233 | s234 | s235 | s236 | s237 | s238 | s239 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | pool_overlap | +0.055 | +0.038 | +0.093 | -0.012 | +0.071 | +0.033 | +0.048 | +0.016 | +0.104 | +0.069 |
| G1 beta=3.87 | pool_overlap | insight_generic | +0.504 | +0.282 | +0.208 | +0.424 | +0.230 | +0.129 | +0.317 | +0.178 | +0.139 | +0.142 |
| G1 beta=3.87 | pool_overlap | insight_global | +0.504 | +0.234 | +0.208 | +0.299 | +0.143 | +0.129 | +0.275 | +0.178 | +0.139 | +0.142 |
| G1 beta=3.87 | pool_overlap | attention_belief | +0.361 | +0.192 | +0.171 | +0.227 | +0.108 | +0.209 | +0.182 | +0.123 | +0.118 | +0.187 |
| G1 beta=3.87 | goal_recog | insight_generic | +0.558 | +0.320 | +0.300 | +0.412 | +0.301 | +0.162 | +0.365 | +0.194 | +0.243 | +0.211 |
| G1 beta=3.87 | goal_recog | insight_global | +0.558 | +0.272 | +0.300 | +0.287 | +0.214 | +0.162 | +0.324 | +0.194 | +0.243 | +0.211 |
| G1 beta=3.87 | goal_recog | goal_recog_matched | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 |
| G1 beta=3.87 | pool_overlap | pool_overlap@count:0 | +0.361 | +0.176 | +0.155 | +0.209 | +0.116 | +0.201 | +0.162 | +0.115 | +0.085 | +0.187 |
| G1 beta=3.87 | pool_overlap@count:0 | insight_generic | +0.142 | +0.106 | +0.052 | +0.215 | +0.113 | -0.071 | +0.155 | +0.063 | +0.054 | -0.045 |
| GR | goal_recog | insight_generic | +0.250 | +0.150 | +0.260 | +0.392 | +0.250 | +0.082 | +0.302 | +0.486 | +0.315 | +0.017 |
| GR | goal_recog | insight_global | +0.250 | +0.104 | +0.260 | +0.297 | +0.150 | +0.082 | +0.259 | +0.486 | +0.315 | +0.017 |
| GR | goal_recog | pool_overlap | +0.000 | -0.038 | +0.012 | +0.016 | -0.041 | +0.010 | +0.043 | +0.030 | +0.005 | -0.003 |
| GR | pool_overlap | insight_generic | +0.250 | +0.188 | +0.248 | +0.377 | +0.291 | +0.072 | +0.259 | +0.456 | +0.310 | +0.020 |
| GR | pool_overlap | insight_global | +0.250 | +0.143 | +0.248 | +0.281 | +0.191 | +0.072 | +0.215 | +0.456 | +0.310 | +0.020 |
| GR | goal_recog | attention_belief | +0.180 | +0.118 | +0.204 | +0.126 | +0.153 | +0.166 | +0.150 | +0.246 | +0.222 | +0.087 |
| GR | goal_recog | goal_recog_matched | +0.078 | -0.077 | +0.016 | +0.017 | -0.013 | +0.163 | +0.085 | +0.062 | +0.071 | +0.017 |
| GR | pool_overlap | pool_overlap@count:0 | +0.140 | +0.157 | +0.138 | +0.065 | +0.141 | +0.156 | +0.025 | +0.129 | +0.198 | +0.090 |

Eligible sessions per seed: G1 beta=3.87: 19 21 22 24 23 24 24 22 21 21; GR: 23 22 23 21 20 22 23 24 24 24

## The pool

| setting | method | n | pool_size | pool_recall | hit5_given_in_pool | median_rank_when_in_pool |
|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | 221 | 160 | 0.582 | 0.755 | 0 |
| G1 beta=3.87 | goal_recog_matched | 221 | 160 | 0.582 | 0.755 | 0 |
| G1 beta=3.87 | pool_overlap | 221 | 160 | 0.582 | 0.667 | 0 |
| GR | goal_recog | 226 | 150 | 0.621 | 0.619 | 0 |
| GR | goal_recog_matched | 226 | 150 | 0.621 | 0.526 | 2 |
| GR | pool_overlap | 226 | 150 | 0.621 | 0.596 | 0 |

`pool_recall`: share of eligible prefixes whose pool holds a candidate matching the destination (row Jaccard 0.5 or more), averaged within a session and then across. `hit5_given_in_pool`: when it does, how often the ranker puts such a candidate in its top five.

## The same plants under G1 and under GR (reported, not decided)

| what | n | g1 | gr | diff | session_lo | session_hi | seed_lo | seed_hi |
|---|---|---|---|---|---|---|---|---|
| goal_recog: GR - G1 | 209 | 0.412 | 0.355 | -0.057 | -0.123 | +0.009 | -0.146 | +0.039 |
| goal_recog_matched: GR - G1 | 209 | 0.412 | 0.314 | -0.097 | -0.161 | -0.034 | -0.195 | -0.001 |
| pool_overlap: GR - G1 | 209 | 0.358 | 0.352 | -0.006 | -0.069 | +0.055 | -0.094 | +0.084 |
| pool_overlap@count:0: GR - G1 | 209 | 0.182 | 0.224 | +0.042 | +0.002 | +0.084 | -0.012 | +0.105 |
| attention_belief: GR - G1 | 209 | 0.170 | 0.188 | +0.018 | -0.017 | +0.055 | -0.027 | +0.066 |
| insight_generic: GR - G1 | 209 | 0.105 | 0.105 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 |
| insight_global: GR - G1 | 209 | 0.134 | 0.134 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 |
| lead goal_recog - insight_generic: GR - G1 | 209 | 0.306 | 0.250 | -0.057 | -0.123 | +0.009 | -0.146 | +0.039 |
| lead goal_recog - insight_global: GR - G1 | 209 | 0.278 | 0.221 | -0.057 | -0.123 | +0.009 | -0.146 | +0.039 |
| lead goal_recog - pool_overlap: GR - G1 | 209 | 0.053 | 0.003 | -0.051 | -0.082 | -0.020 | -0.081 | -0.023 |

## Cost per eligible prefix (means)

| setting | method | seconds | queries | ll_evals |
|---|---|---|---|---|
| G1 beta=3.87 | attention_belief | 0.050 | 0.3 | 0 |
| G1 beta=3.87 | goal_recog | 0.175 | 0.7 | 113 |
| G1 beta=3.87 | goal_recog_matched | 0.027 | 0.0 | 113 |
| G1 beta=3.87 | insight_generic | 0.000 | 0.0 | 0 |
| G1 beta=3.87 | insight_global | 0.000 | 0.0 | 0 |
| G1 beta=3.87 | pool_overlap | 0.021 | 0.0 | 0 |
| G1 beta=3.87 | pool_overlap@count:0 | 0.021 | 0.0 | 0 |
| GR | attention_belief | 0.033 | 0.3 | 0 |
| GR | goal_recog | 0.106 | 0.7 | 85 |
| GR | goal_recog_matched | 0.734 | 0.1 | 0 |
| GR | insight_generic | 0.000 | 0.0 | 0 |
| GR | insight_global | 0.000 | 0.0 | 0 |
| GR | pool_overlap | 0.014 | 0.0 | 0 |
| GR | pool_overlap@count:0 | 0.013 | 0.0 | 0 |

Method timeouts or failures: none

