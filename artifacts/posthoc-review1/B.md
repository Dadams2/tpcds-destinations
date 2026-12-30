**Run 1** (corner; 28 sessions per seed, setting and sharing: 24 with a target, 4 without)

| setting | sharing | sessions | with_goal | arrived | never_arrive | arrived_at_step_1 | arrived_at_step_2 | n_contributing | eligible_per_session_mean |
|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | shared | 280 | 240 | 220 | 20 | 0 | 1 | 219 | 10.82 |
| G1 beta=3.87 | unique | 280 | 240 | 229 | 11 | 0 | 0 | 229 | 11.68 |
| G2 | shared | 280 | 240 | 230 | 10 | 0 | 0 | 230 | 19.28 |
| G2 | unique | 280 | 240 | 230 | 10 | 0 | 0 | 230 | 19.62 |

**Run 2** (profiles), shares pooled

| profile | arm_label | sessions | directed | directed_arrived | n_contributing | eligible_prefixes | eligible_per_session_mean |
|---|---|---|---|---|---|---|---|
| esw | one to go | 1800 | 890 | 130 | 862 | 30394 | 35.26 |
| esw | two to go | 1800 | 890 | 54 | 889 | 32817 | 36.91 |
| rda | one to go | 1800 | 890 | 91 | 498 | 2148 | 4.31 |
| rda | two to go | 1800 | 890 | 8 | 557 | 2374 | 4.26 |
| react_ida | one to go | 1800 | 890 | 153 | 505 | 2343 | 4.64 |
| react_ida | two to go | 1800 | 890 | 22 | 586 | 3246 | 5.54 |
| sqlshare | one to go | 1800 | 890 | 40 | 332 | 2611 | 7.86 |
| sqlshare | two to go | 1800 | 890 | 7 | 349 | 2720 | 7.79 |
| trivago | one to go | 1800 | 890 | 48 | 490 | 2810 | 5.73 |
| trivago | two to go | 1800 | 890 | 4 | 547 | 3257 | 5.95 |

**Run 2 (profiles), per cell** (n_contributing is the n of `hit` in the published cells.csv)

| arm_label | profile | share | sessions | directed | directed_arrived | n_contributing | eligible_per_session_mean | eligible_per_session_median |
|---|---|---|---|---|---|---|---|---|
| two to go | esw | 0.25 | 600 | 140 | 8 | 140 | 40.25 | 35.50 |
| two to go | esw | 0.50 | 600 | 300 | 21 | 299 | 34.98 | 29.00 |
| two to go | esw | 0.75 | 600 | 450 | 25 | 450 | 37.16 | 31.50 |
| two to go | rda | 0.25 | 600 | 140 | 2 | 93 | 3.73 | 2.00 |
| two to go | rda | 0.50 | 600 | 300 | 2 | 179 | 4.33 | 3.00 |
| two to go | rda | 0.75 | 600 | 450 | 4 | 285 | 4.39 | 3.00 |
| two to go | react_ida | 0.25 | 600 | 140 | 5 | 95 | 5.13 | 3.00 |
| two to go | react_ida | 0.50 | 600 | 300 | 7 | 196 | 5.59 | 4.00 |
| two to go | react_ida | 0.75 | 600 | 450 | 10 | 295 | 5.64 | 4.00 |
| two to go | sqlshare | 0.25 | 600 | 140 | 1 | 53 | 8.55 | 6.00 |
| two to go | sqlshare | 0.50 | 600 | 300 | 2 | 115 | 8.14 | 4.00 |
| two to go | sqlshare | 0.75 | 600 | 450 | 4 | 181 | 7.35 | 4.00 |
| two to go | trivago | 0.25 | 600 | 140 | 0 | 80 | 6.15 | 4.00 |
| two to go | trivago | 0.50 | 600 | 300 | 1 | 186 | 6.29 | 4.00 |
| two to go | trivago | 0.75 | 600 | 450 | 3 | 281 | 5.68 | 3.00 |
| one to go | esw | 0.25 | 600 | 140 | 22 | 135 | 39.29 | 33.00 |
| one to go | esw | 0.50 | 600 | 300 | 45 | 291 | 33.44 | 26.00 |
| one to go | esw | 0.75 | 600 | 450 | 63 | 436 | 35.23 | 30.00 |
| one to go | rda | 0.25 | 600 | 140 | 16 | 74 | 3.92 | 3.00 |
| one to go | rda | 0.50 | 600 | 300 | 36 | 170 | 3.95 | 3.00 |
| one to go | rda | 0.75 | 600 | 450 | 39 | 254 | 4.67 | 3.00 |
| one to go | react_ida | 0.25 | 600 | 140 | 23 | 83 | 4.01 | 3.00 |
| one to go | react_ida | 0.50 | 600 | 300 | 48 | 169 | 4.50 | 3.00 |
| one to go | react_ida | 0.75 | 600 | 450 | 82 | 253 | 4.94 | 4.00 |
| one to go | sqlshare | 0.25 | 600 | 140 | 8 | 48 | 7.79 | 6.00 |
| one to go | sqlshare | 0.50 | 600 | 300 | 12 | 111 | 8.23 | 4.00 |
| one to go | sqlshare | 0.75 | 600 | 450 | 20 | 173 | 7.65 | 4.00 |
| one to go | trivago | 0.25 | 600 | 140 | 6 | 78 | 5.59 | 4.00 |
| one to go | trivago | 0.50 | 600 | 300 | 20 | 154 | 5.77 | 4.00 |
| one to go | trivago | 0.75 | 600 | 450 | 22 | 258 | 5.76 | 4.00 |

**Run 3 (beta), per cell** (n_contributing is the n of `hit` in the published cells.csv)

| arm_label | profile | rationality | sessions | directed | directed_arrived | n_contributing | eligible_per_session_mean | eligible_per_session_median |
|---|---|---|---|---|---|---|---|---|
| two to go | esw | 0.0 | 600 | 294 | 0 | 294 | 40.33 | 35.00 |
| two to go | esw | 1.0 | 600 | 294 | 0 | 294 | 40.33 | 35.00 |
| two to go | esw | 3.87 | 600 | 294 | 128 | 294 | 29.05 | 25.00 |
| two to go | esw | inf | 600 | 294 | 152 | 294 | 26.48 | 22.00 |
| two to go | esw | label | 600 | 294 | 29 | 294 | 38.40 | 31.00 |
| two to go | rda | 0.0 | 600 | 294 | 0 | 173 | 4.22 | 3.00 |
| two to go | rda | 1.0 | 600 | 294 | 0 | 181 | 4.69 | 3.00 |
| two to go | rda | 3.87 | 600 | 294 | 11 | 178 | 4.37 | 3.00 |
| two to go | rda | inf | 600 | 294 | 9 | 182 | 4.18 | 3.00 |
| two to go | rda | label | 600 | 294 | 3 | 186 | 4.36 | 3.00 |
| two to go | react_ida | 0.0 | 600 | 294 | 0 | 190 | 5.54 | 4.00 |
| two to go | react_ida | 1.0 | 600 | 294 | 0 | 190 | 5.64 | 4.00 |
| two to go | react_ida | 3.87 | 600 | 294 | 21 | 189 | 5.19 | 4.00 |
| two to go | react_ida | inf | 600 | 294 | 26 | 190 | 4.97 | 4.00 |
| two to go | react_ida | label | 600 | 294 | 4 | 198 | 6.19 | 4.00 |
| two to go | sqlshare | 0.0 | 600 | 294 | 0 | 120 | 6.83 | 4.00 |
| two to go | sqlshare | 1.0 | 600 | 294 | 0 | 120 | 6.83 | 4.00 |
| two to go | sqlshare | 3.87 | 600 | 294 | 13 | 118 | 6.14 | 4.00 |
| two to go | sqlshare | inf | 600 | 294 | 15 | 119 | 5.55 | 4.00 |
| two to go | sqlshare | label | 600 | 294 | 3 | 120 | 6.51 | 4.00 |
| two to go | trivago | 0.0 | 600 | 294 | 0 | 181 | 6.37 | 4.00 |
| two to go | trivago | 1.0 | 600 | 294 | 0 | 181 | 6.49 | 4.00 |
| two to go | trivago | 3.87 | 600 | 294 | 5 | 180 | 5.80 | 4.00 |
| two to go | trivago | inf | 600 | 294 | 6 | 183 | 6.25 | 4.00 |
| two to go | trivago | label | 600 | 294 | 1 | 180 | 6.48 | 4.00 |
| one to go | esw | 0.0 | 600 | 294 | 1 | 294 | 40.29 | 35.00 |
| one to go | esw | 1.0 | 600 | 294 | 2 | 294 | 40.22 | 34.50 |
| one to go | esw | 3.87 | 600 | 294 | 170 | 281 | 24.66 | 21.00 |
| one to go | esw | inf | 600 | 294 | 175 | 273 | 23.62 | 20.00 |
| one to go | esw | label | 600 | 294 | 41 | 291 | 36.97 | 31.00 |
| one to go | rda | 0.0 | 600 | 294 | 0 | 190 | 3.88 | 2.00 |
| one to go | rda | 1.0 | 600 | 294 | 0 | 189 | 3.90 | 2.00 |
| one to go | rda | 3.87 | 600 | 294 | 62 | 152 | 3.82 | 2.50 |
| one to go | rda | inf | 600 | 294 | 75 | 150 | 4.09 | 2.00 |
| one to go | rda | label | 600 | 294 | 45 | 167 | 4.38 | 3.00 |
| one to go | react_ida | 0.0 | 600 | 294 | 0 | 176 | 5.99 | 4.00 |
| one to go | react_ida | 1.0 | 600 | 294 | 1 | 175 | 5.85 | 4.00 |
| one to go | react_ida | 3.87 | 600 | 294 | 87 | 157 | 3.89 | 3.00 |
| one to go | react_ida | inf | 600 | 294 | 108 | 155 | 4.09 | 3.00 |
| one to go | react_ida | label | 600 | 294 | 40 | 172 | 5.16 | 3.00 |
| one to go | sqlshare | 0.0 | 600 | 294 | 0 | 120 | 6.83 | 4.00 |
| one to go | sqlshare | 1.0 | 600 | 294 | 0 | 120 | 6.83 | 4.00 |
| one to go | sqlshare | 3.87 | 600 | 294 | 36 | 112 | 5.42 | 4.00 |
| one to go | sqlshare | inf | 600 | 294 | 39 | 107 | 5.82 | 4.00 |
| one to go | sqlshare | label | 600 | 294 | 23 | 113 | 5.82 | 4.00 |
| one to go | trivago | 0.0 | 600 | 294 | 0 | 172 | 5.91 | 4.00 |
| one to go | trivago | 1.0 | 600 | 294 | 2 | 171 | 6.02 | 4.00 |
| one to go | trivago | 3.87 | 600 | 294 | 35 | 156 | 5.73 | 4.00 |
| one to go | trivago | inf | 600 | 294 | 35 | 164 | 5.21 | 4.00 |
| one to go | trivago | label | 600 | 294 | 20 | 166 | 5.57 | 4.00 |

**Run 4 (dials), per cell** (n_contributing is the n of `hit_active` in the published cells.csv)

| arm_label | dials | sessions | directed | with_goal_ever | directed_arrived | n_contributing | contributing_undirected | eligible_per_session_mean | eligible_per_session_median |
|---|---|---|---|---|---|---|---|---|---|
| two to go | a0.5 | 600 | 321 | 350 | 162 | 325 | 22 | 8.07 | 6.00 |
| two to go | a1.0 | 600 | 321 | 370 | 189 | 327 | 33 | 7.05 | 5.00 |
| two to go | aspiration:a0=0.9,delta=0.018 | 600 | 321 | 321 | 251 | 310 | 0 | 15.45 | 14.00 |
| two to go | green:b0=15,g=0 | 600 | 321 | 321 | 163 | 310 | 0 | 10.11 | 13.00 |
| two to go | green:b0=15,g=3 | 600 | 321 | 321 | 200 | 310 | 0 | 11.68 | 13.00 |
| two to go | green:b0=5,g=3 | 600 | 321 | 321 | 73 | 310 | 0 | 4.87 | 6.00 |
| two to go | cutoff:c=0.06 | 600 | 321 | 321 | 161 | 310 | 0 | 10.76 | 7.00 |
| two to go | frustration:k=9 | 600 | 321 | 321 | 136 | 310 | 0 | 8.39 | 8.00 |
| two to go | g0.1U | 600 | 321 | 321 | 113 | 308 | 0 | 9.74 | 9.00 |
| two to go | g0.25R | 600 | 321 | 321 | 118 | 308 | 0 | 9.56 | 8.00 |
| two to go | g0.25U | 600 | 321 | 321 | 90 | 308 | 0 | 10.24 | 9.00 |
| two to go | g0.65U | 600 | 321 | 321 | 43 | 314 | 0 | 11.44 | 10.00 |
| two to go | g1.0R | 600 | 321 | 321 | 87 | 315 | 0 | 10.13 | 9.00 |
| two to go | g1.0U | 600 | 321 | 321 | 16 | 317 | 0 | 11.96 | 11.00 |
| two to go | aspiration:a0=0.8,delta=0.018 | 600 | 321 | 321 | 232 | 310 | 0 | 14.21 | 13.00 |
| two to go | cutoff:c=0.325 | 600 | 321 | 321 | 290 | 310 | 0 | 17.81 | 14.00 |
| two to go | frustration:k=5 | 600 | 321 | 321 | 69 | 310 | 0 | 4.41 | 4.00 |
| two to go | mvt:w=3 | 600 | 321 | 321 | 47 | 310 | 0 | 2.64 | 2.00 |
| two to go | mvt:w=10 | 600 | 321 | 321 | 151 | 310 | 0 | 9.30 | 9.00 |
| two to go | off | 600 | 321 | 321 | 136 | 308 | 0 | 9.07 | 8.00 |
| one to go | a0.5 | 600 | 321 | 463 | 197 | 325 | 99 | 7.59 | 6.00 |
| one to go | a1.0 | 600 | 321 | 591 | 231 | 348 | 159 | 6.43 | 5.00 |
| one to go | aspiration:a0=1.0,delta=0.018 | 600 | 321 | 321 | 291 | 254 | 0 | 13.78 | 11.00 |
| one to go | green:b0=15,g=0 | 600 | 321 | 321 | 222 | 254 | 0 | 8.63 | 11.00 |
| one to go | green:b0=15,g=3 | 600 | 321 | 321 | 222 | 254 | 0 | 8.64 | 11.00 |
| one to go | green:b0=5,g=3 | 600 | 321 | 321 | 121 | 254 | 0 | 2.77 | 3.00 |
| one to go | cutoff:c=0.02 | 600 | 321 | 321 | 176 | 177 | 0 | 10.08 | 5.00 |
| one to go | frustration:k=11 | 600 | 321 | 321 | 189 | 254 | 0 | 6.70 | 9.00 |
| one to go | g0.1U | 600 | 321 | 321 | 167 | 251 | 0 | 9.12 | 7.00 |
| one to go | g0.25R | 600 | 321 | 321 | 166 | 253 | 0 | 8.86 | 7.00 |
| one to go | g0.25U | 600 | 321 | 321 | 142 | 253 | 0 | 10.09 | 9.00 |
| one to go | g0.65U | 600 | 321 | 321 | 95 | 261 | 0 | 11.40 | 10.00 |
| one to go | g1.0R | 600 | 321 | 321 | 137 | 267 | 0 | 9.89 | 8.00 |
| one to go | g1.0U | 600 | 321 | 321 | 68 | 267 | 0 | 12.08 | 11.00 |
| one to go | aspiration:a0=0.8,delta=0.018 | 600 | 321 | 321 | 270 | 254 | 0 | 12.17 | 11.00 |
| one to go | cutoff:c=0.325 | 600 | 321 | 321 | 310 | 254 | 0 | 14.50 | 11.00 |
| one to go | frustration:k=5 | 600 | 321 | 321 | 121 | 254 | 0 | 2.77 | 3.00 |
| one to go | mvt:w=3 | 600 | 321 | 321 | 117 | 254 | 0 | 2.64 | 2.00 |
| one to go | mvt:w=11 | 600 | 321 | 321 | 204 | 254 | 0 | 8.00 | 10.00 |
| one to go | off | 600 | 321 | 321 | 196 | 251 | 0 | 8.01 | 6.00 |
