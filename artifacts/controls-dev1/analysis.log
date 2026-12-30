# Controls: tables from `artifacts/controls-dev1/sweep`

Seeds 0-9 (10). Slice: unique sessions that arrive, one or more actions observed, two or more steps before arrival. Intervals are 95%.

## Sessions

| setting | sessions | arrived | arrival_rate | eligible_sessions | eligible_prefixes | prefixes_per_session | arrival_step | steps | improving | improving_eligible | eligible_per_seed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | 240 | 233 | 0.971 | 231 | 2866 | 12.41 | 14.30 | 15.05 | 0.924 | 0.932 | 24 23 24 24 23 23 22 24 22 22 |
| GR | 240 | 224 | 0.933 | 222 | 1379 | 6.21 | 8.16 | 10.28 | 0.924 | 0.979 | 23 22 23 20 22 24 22 22 22 22 |

`improving` is the share of filter and relax moves that reduce the predicate mismatch (`run._improving_share`), over all sessions with a destination and over the eligible ones.

## hit@5

| setting | method | n | hit5 | session_lo | session_hi | seed_lo | seed_hi | seed_min | seed_max |
|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | 231 | 0.400 | 0.357 | 0.442 | 0.371 | 0.425 | 0.308 | 0.474 |
| G1 beta=3.87 | goal_recog_matched | 231 | 0.400 | 0.357 | 0.442 | 0.371 | 0.425 | 0.308 | 0.474 |
| G1 beta=3.87 | pool_overlap | 231 | 0.348 | 0.306 | 0.392 | 0.315 | 0.385 | 0.268 | 0.454 |
| G1 beta=3.87 | pool_overlap@count:0 | 231 | 0.163 | 0.138 | 0.188 | 0.136 | 0.194 | 0.099 | 0.270 |
| G1 beta=3.87 | attention_belief | 231 | 0.147 | 0.124 | 0.168 | 0.123 | 0.173 | 0.099 | 0.240 |
| G1 beta=3.87 | insight_generic | 231 | 0.130 | 0.087 | 0.173 | 0.103 | 0.160 | 0.043 | 0.217 |
| G1 beta=3.87 | insight_global | 231 | 0.130 | 0.087 | 0.173 | 0.103 | 0.160 | 0.043 | 0.217 |
| GR | goal_recog | 222 | 0.326 | 0.276 | 0.374 | 0.253 | 0.396 | 0.141 | 0.499 |
| GR | goal_recog_matched | 222 | 0.285 | 0.238 | 0.334 | 0.207 | 0.360 | 0.098 | 0.456 |
| GR | pool_overlap | 222 | 0.316 | 0.266 | 0.364 | 0.247 | 0.383 | 0.141 | 0.454 |
| GR | pool_overlap@count:0 | 222 | 0.228 | 0.187 | 0.271 | 0.168 | 0.289 | 0.085 | 0.370 |
| GR | attention_belief | 222 | 0.195 | 0.161 | 0.230 | 0.149 | 0.242 | 0.088 | 0.324 |
| GR | insight_generic | 222 | 0.135 | 0.090 | 0.185 | 0.106 | 0.167 | 0.045 | 0.227 |
| GR | insight_global | 222 | 0.135 | 0.090 | 0.185 | 0.106 | 0.167 | 0.045 | 0.227 |

## Paired differences (a - b, over sessions)

| setting | a | b | n | mean_a | mean_b | diff | wilcoxon_p | session_lo | session_hi | seed_lo | seed_hi | seeds_positive | seeds_negative | seed_min | seed_max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | pool_overlap | 231 | 0.400 | 0.348 | +0.051 | 1.1e-06 | +0.030 | +0.073 | +0.033 | +0.070 | 10 | 0 | +0.017 | +0.117 |
| G1 beta=3.87 | pool_overlap | insight_generic | 231 | 0.348 | 0.130 | +0.219 | 2.7e-10 | +0.157 | +0.280 | +0.172 | +0.269 | 10 | 0 | +0.122 | +0.371 |
| G1 beta=3.87 | pool_overlap | insight_global | 231 | 0.348 | 0.130 | +0.219 | 2.7e-10 | +0.157 | +0.280 | +0.172 | +0.269 | 10 | 0 | +0.122 | +0.371 |
| G1 beta=3.87 | pool_overlap | attention_belief | 231 | 0.348 | 0.147 | +0.202 | 3.3e-21 | +0.168 | +0.235 | +0.172 | +0.228 | 10 | 0 | +0.099 | +0.251 |
| G1 beta=3.87 | goal_recog | insight_generic | 231 | 0.400 | 0.130 | +0.270 | 5.6e-15 | +0.212 | +0.327 | +0.233 | +0.308 | 10 | 0 | +0.183 | +0.389 |
| G1 beta=3.87 | goal_recog | insight_global | 231 | 0.400 | 0.130 | +0.270 | 5.6e-15 | +0.212 | +0.327 | +0.233 | +0.308 | 10 | 0 | +0.183 | +0.389 |
| G1 beta=3.87 | goal_recog | goal_recog_matched | 231 | 0.400 | 0.400 | +0.000 | 1 | +0.000 | +0.000 | +0.000 | +0.000 | 0 | 0 | +0.000 | +0.000 |
| G1 beta=3.87 | pool_overlap | pool_overlap@count:0 | 231 | 0.348 | 0.163 | +0.186 | 3e-20 | +0.152 | +0.219 | +0.159 | +0.212 | 10 | 0 | +0.099 | +0.251 |
| G1 beta=3.87 | pool_overlap@count:0 | insight_generic | 231 | 0.163 | 0.130 | +0.033 | 0.00012 | -0.021 | +0.081 | -0.009 | +0.075 | 6 | 4 | -0.073 | +0.140 |
| GR | goal_recog | insight_generic | 222 | 0.326 | 0.135 | +0.191 | 2.6e-06 | +0.119 | +0.258 | +0.110 | +0.264 | 8 | 2 | -0.042 | +0.374 |
| GR | goal_recog | insight_global | 222 | 0.326 | 0.135 | +0.191 | 2.6e-06 | +0.119 | +0.258 | +0.110 | +0.264 | 8 | 2 | -0.042 | +0.374 |
| GR | goal_recog | pool_overlap | 222 | 0.326 | 0.316 | +0.010 | 0.32 | -0.013 | +0.033 | -0.019 | +0.040 | 5 | 2 | -0.068 | +0.079 |
| GR | pool_overlap | insight_generic | 222 | 0.316 | 0.135 | +0.181 | 3.8e-05 | +0.110 | +0.249 | +0.102 | +0.253 | 8 | 2 | -0.054 | +0.317 |
| GR | pool_overlap | insight_global | 222 | 0.316 | 0.135 | +0.181 | 3.8e-05 | +0.110 | +0.249 | +0.102 | +0.253 | 8 | 2 | -0.054 | +0.317 |
| GR | goal_recog | attention_belief | 222 | 0.326 | 0.195 | +0.131 | 1.6e-12 | +0.096 | +0.165 | +0.095 | +0.167 | 10 | 0 | +0.045 | +0.226 |
| GR | goal_recog | goal_recog_matched | 222 | 0.326 | 0.285 | +0.041 | 0.0047 | +0.010 | +0.070 | +0.018 | +0.062 | 9 | 1 | -0.037 | +0.100 |
| GR | pool_overlap | pool_overlap@count:0 | 222 | 0.316 | 0.228 | +0.088 | 2.2e-11 | +0.064 | +0.113 | +0.066 | +0.111 | 10 | 0 | +0.024 | +0.168 |

## Per-seed differences

| setting | a | b | s0 | s1 | s2 | s3 | s4 | s5 | s6 | s7 | s8 | s9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | pool_overlap | +0.039 | +0.068 | +0.070 | +0.031 | +0.017 | +0.021 | +0.117 | +0.092 | +0.033 | +0.022 |
| G1 beta=3.87 | pool_overlap | insight_generic | +0.143 | +0.126 | +0.239 | +0.208 | +0.371 | +0.323 | +0.122 | +0.148 | +0.247 | +0.263 |
| G1 beta=3.87 | pool_overlap | insight_global | +0.143 | +0.126 | +0.239 | +0.208 | +0.371 | +0.323 | +0.122 | +0.148 | +0.247 | +0.263 |
| G1 beta=3.87 | pool_overlap | attention_belief | +0.169 | +0.243 | +0.172 | +0.251 | +0.248 | +0.213 | +0.179 | +0.099 | +0.219 | +0.232 |
| G1 beta=3.87 | goal_recog | insight_generic | +0.183 | +0.194 | +0.309 | +0.239 | +0.389 | +0.344 | +0.239 | +0.240 | +0.281 | +0.285 |
| G1 beta=3.87 | goal_recog | insight_global | +0.183 | +0.194 | +0.309 | +0.239 | +0.389 | +0.344 | +0.239 | +0.240 | +0.281 | +0.285 |
| G1 beta=3.87 | goal_recog | goal_recog_matched | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 |
| G1 beta=3.87 | pool_overlap | pool_overlap@count:0 | +0.169 | +0.199 | +0.170 | +0.251 | +0.234 | +0.184 | +0.143 | +0.099 | +0.179 | +0.232 |
| G1 beta=3.87 | pool_overlap@count:0 | insight_generic | -0.026 | -0.073 | +0.069 | -0.043 | +0.137 | +0.140 | -0.021 | +0.049 | +0.068 | +0.031 |
| GR | goal_recog | insight_generic | +0.183 | -0.042 | +0.234 | -0.015 | +0.096 | +0.374 | +0.259 | +0.251 | +0.249 | +0.280 |
| GR | goal_recog | insight_global | +0.183 | -0.042 | +0.234 | -0.015 | +0.096 | +0.374 | +0.259 | +0.251 | +0.249 | +0.280 |
| GR | goal_recog | pool_overlap | +0.000 | +0.012 | +0.045 | +0.000 | +0.000 | +0.076 | +0.079 | -0.064 | -0.068 | +0.008 |
| GR | pool_overlap | insight_generic | +0.183 | -0.054 | +0.189 | -0.015 | +0.096 | +0.298 | +0.180 | +0.314 | +0.317 | +0.271 |
| GR | pool_overlap | insight_global | +0.183 | -0.054 | +0.189 | -0.015 | +0.096 | +0.298 | +0.180 | +0.314 | +0.317 | +0.271 |
| GR | goal_recog | attention_belief | +0.138 | +0.070 | +0.131 | +0.097 | +0.045 | +0.206 | +0.226 | +0.134 | +0.062 | +0.187 |
| GR | goal_recog | goal_recog_matched | +0.053 | +0.013 | +0.066 | +0.087 | +0.042 | +0.043 | +0.024 | +0.017 | -0.037 | +0.100 |
| GR | pool_overlap | pool_overlap@count:0 | +0.116 | +0.024 | +0.066 | +0.097 | +0.056 | +0.076 | +0.090 | +0.100 | +0.084 | +0.168 |

Eligible sessions per seed: G1 beta=3.87: 24 23 24 24 23 23 22 24 22 22; GR: 23 22 23 20 22 24 22 22 22 22

## The pool

| setting | method | n | pool_size | pool_recall | hit5_given_in_pool | median_rank_when_in_pool |
|---|---|---|---|---|---|---|
| G1 beta=3.87 | goal_recog | 231 | 160 | 0.615 | 0.709 | 0 |
| G1 beta=3.87 | goal_recog_matched | 231 | 160 | 0.615 | 0.709 | 0 |
| G1 beta=3.87 | pool_overlap | 231 | 160 | 0.615 | 0.633 | 0 |
| GR | goal_recog | 222 | 148 | 0.648 | 0.581 | 0 |
| GR | goal_recog_matched | 222 | 148 | 0.648 | 0.492 | 2 |
| GR | pool_overlap | 222 | 148 | 0.648 | 0.537 | 1 |

`pool_recall`: share of eligible prefixes whose pool holds a candidate matching the destination (row Jaccard 0.5 or more), averaged within a session and then across. `hit5_given_in_pool`: when it does, how often the ranker puts such a candidate in its top five.

## The same plants under G1 and under GR (reported, not decided)

| what | n | g1 | gr | diff | session_lo | session_hi | seed_lo | seed_hi |
|---|---|---|---|---|---|---|---|---|
| goal_recog: GR - G1 | 214 | 0.413 | 0.326 | -0.087 | -0.147 | -0.027 | -0.164 | -0.014 |
| goal_recog_matched: GR - G1 | 214 | 0.413 | 0.287 | -0.126 | -0.189 | -0.065 | -0.209 | -0.048 |
| pool_overlap: GR - G1 | 214 | 0.358 | 0.316 | -0.041 | -0.100 | +0.019 | -0.128 | +0.034 |
| pool_overlap@count:0: GR - G1 | 214 | 0.167 | 0.233 | +0.065 | +0.023 | +0.108 | +0.010 | +0.118 |
| attention_belief: GR - G1 | 214 | 0.152 | 0.198 | +0.046 | +0.009 | +0.086 | +0.006 | +0.087 |
| insight_generic: GR - G1 | 214 | 0.140 | 0.140 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 |
| insight_global: GR - G1 | 214 | 0.140 | 0.140 | +0.000 | +0.000 | +0.000 | +0.000 | +0.000 |
| lead goal_recog - insight_generic: GR - G1 | 214 | 0.273 | 0.186 | -0.087 | -0.147 | -0.027 | -0.164 | -0.014 |
| lead goal_recog - insight_global: GR - G1 | 214 | 0.273 | 0.186 | -0.087 | -0.147 | -0.027 | -0.164 | -0.014 |
| lead goal_recog - pool_overlap: GR - G1 | 214 | 0.055 | 0.010 | -0.045 | -0.075 | -0.014 | -0.080 | -0.010 |

## Cost per eligible prefix (means)

| setting | method | seconds | queries | ll_evals |
|---|---|---|---|---|
| G1 beta=3.87 | attention_belief | 0.044 | 0.3 | 0 |
| G1 beta=3.87 | goal_recog | 0.152 | 0.7 | 112 |
| G1 beta=3.87 | goal_recog_matched | 0.024 | 0.0 | 112 |
| G1 beta=3.87 | insight_generic | 0.000 | 0.0 | 0 |
| G1 beta=3.87 | insight_global | 0.000 | 0.0 | 0 |
| G1 beta=3.87 | pool_overlap | 0.018 | 0.0 | 0 |
| G1 beta=3.87 | pool_overlap@count:0 | 0.018 | 0.0 | 0 |
| GR | attention_belief | 0.045 | 0.3 | 0 |
| GR | goal_recog | 0.119 | 0.7 | 83 |
| GR | goal_recog_matched | 1.067 | 0.0 | 0 |
| GR | insight_generic | 0.000 | 0.0 | 0 |
| GR | insight_global | 0.000 | 0.0 | 0 |
| GR | pool_overlap | 0.013 | 0.0 | 0 |
| GR | pool_overlap@count:0 | 0.013 | 0.0 | 0 |

Method timeouts or failures: setting  method            
GR       goal_recog_matched    12

