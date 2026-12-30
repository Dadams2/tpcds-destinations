# Post-hoc re-aggregations for review 1

Descriptive re-analyses of the four held-out runs, computed only from the per-prefix files each run
stored (`points.csv.gz`). No method, generator or database build was run, and no real log was read.
These are sensitivity and descriptive tables; the registered analyses stay as published.

| Run | Seeds | Stored outputs read |
|---|---|---|
| 1 corner (G1/G2) | 110-119 | `tpcds-destinations/artifacts/tpcds-dest-heldout2` (main checkout) |
| 2 profiles (GP v2) | 180-189 | `artifacts/gp-v2-heldout1/cells/*` (worktree `process-model`) |
| 3 rationality (beta) | 190-199 | `artifacts/gp-beta-heldout1/cells/*` (worktree `process-model`) |
| 4 behaviour dials | 200-209 | `artifacts/dials-heldout1/cells/*`, `analysis-complete/cells.csv` (worktree `dials`) |

Scripts: `common.py` (loading), `reproduce.py`, `analysis_A.py` ... `analysis_E.py`, `make_summary.py`;
`env.sh` sets the environment. Every pooled estimate, n, false-destination rate and AUROC recomputed
for runs 2-4 is asserted equal to the value in the run's published `cells.csv`; the run-1 selective
numbers are asserted equal to its `risk_coverage.csv`.

## Reproduction checks

| run | quantity | published | recomputed | match |
|---|---|---|---|---|
| 1 | H1: goal_recog / insight_generic / insight_global hit@5; n sessions | 0.39 / 0.1 / 0.13 / 229 | 0.3897 / 0.1048 / 0.1266 / 229 | yes |
| 1 | H1: goal_recog - insight_generic (the note prints +0.29, the difference of the two rounded means) | 0.29 | 0.2849 | NO |
| 1 | H1: Wilcoxon p (published "p ~ 2e-17") | 2e-17 | 1.74e-17 | yes |
| 2 | H1a ESW two to go, GR - IG, shares pooled: value, lo, hi, n | 0.125 / 0.099 / 0.151 / 889 | 0.1255 / 0.0994 / 0.1511 / 889 | yes |
| 3 | H5a ESW two to go beta_contrast (inf - 0), GR - IG: value, lo, hi, n (sessions over the four betas) | 0.562 / 0.503 / 0.623 / 1176 | 0.5616 / 0.5027 / 0.6228 / 1176 | yes |
| 4 | H7a two to go dial_contrast gamma 1 U, GR - IG: value, lo, hi, n | -0.28 / -0.327 / -0.232 / 307 | -0.2795 / -0.3267 / -0.2323 / 307 | yes |

- Run 1: 0.39 against 0.10 on 229 sessions reproduces. The unrounded difference is 0.3897 - 0.1048 =
  0.2849, which prints as +0.28; the note's "+0.29" is the difference of the two rounded means.
- Run 3: the published n of 1,176 for H5a is the number of scored sessions over the four numeric
  beta cells (294 each). The contrast itself uses the beta = inf and beta = 0 cells (294 + 294).
  `gp_eval.trend_rows` resamples sessions within each cell independently (the cells hold different
  sessions); the results note describes the contrast as "paired by session across the two cells".

## A. Per-seed sensitivity

Each row: the pooled estimate and its n as published; the session-bootstrap interval (published
`cells.csv` for runs 2-4; computed here for run 1, whose registered test is a Wilcoxon signed-rank
test with no interval); the seed-level bootstrap interval (the ten seeds resampled with replacement,
2,000 resamples, seed 0; statistic = the pooled session mean on the resampled seeds, so a seed drawn
twice counts twice; for the run-3 contrast the seeds are resampled jointly for both cells); how many
of the ten per-seed values have the pooled estimate's sign, the opposite sign, or are exactly zero;
the smallest and largest per-seed value; and the range of eligible sessions per seed.
CSV: `A_seed_sensitivity.csv`, `A_per_seed.csv`.

**Run 1**

| estimate | pooled | n | session 95% CI | seed-bootstrap 95% CI | seeds same / opposite / zero | seed min | seed max | sessions per seed |
|---|---|---|---|---|---|---|---|---|
| G1 at beta-hat, H1 slice: goal_recog - insight_generic | +0.285 | 229 | [+0.234, +0.339] | [+0.230, +0.330] | 10 / 0 / 0 | +0.088 | +0.390 | 21-24 |
| G1 at beta-hat, H1 slice: goal_recog - insight_global | +0.263 | 229 | [+0.211, +0.318] | [+0.202, +0.312] | 10 / 0 / 0 | +0.047 | +0.348 | 21-24 |

Per-seed value (eligible sessions):

| estimate | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 at beta-hat, H1 slice: goal_recog - insight_generic | +0.297 (21) | +0.317 (23) | +0.283 (23) | +0.348 (23) | +0.195 (23) | +0.334 (24) | +0.088 (24) | +0.390 (23) | +0.308 (21) | +0.299 (24) |
| G1 at beta-hat, H1 slice: goal_recog - insight_global | +0.297 (21) | +0.230 (23) | +0.239 (23) | +0.348 (23) | +0.195 (23) | +0.334 (24) | +0.047 (24) | +0.346 (23) | +0.308 (21) | +0.299 (24) |

**Run 2**

| estimate | pooled | n | session 95% CI | seed-bootstrap 95% CI | seeds same / opposite / zero | seed min | seed max | sessions per seed |
|---|---|---|---|---|---|---|---|---|
| esw, two to go, shares pooled: goal_recog - insight_global | +0.125 | 889 | [+0.099, +0.151] | [+0.080, +0.163] | 9 / 1 / 0 | -0.031 | +0.231 | 76-100 |
| sqlshare, two to go, shares pooled: goal_recog - insight_global | +0.001 | 349 | [-0.030, +0.035] | [-0.048, +0.046] | 6 / 4 / 0 | -0.152 | +0.131 | 27-46 |
| rda, two to go, shares pooled: goal_recog - insight_global | -0.030 | 557 | [-0.063, +0.001] | [-0.066, +0.003] | 7 / 3 / 0 | -0.135 | +0.058 | 42-62 |
| react_ida, two to go, shares pooled: goal_recog - insight_global | -0.030 | 586 | [-0.059, -0.002] | [-0.067, +0.004] | 6 / 4 / 0 | -0.146 | +0.070 | 51-66 |
| trivago, two to go, shares pooled: goal_recog - insight_global | -0.026 | 547 | [-0.054, +0.001] | [-0.072, +0.012] | 6 / 4 / 0 | -0.166 | +0.053 | 47-62 |
| esw, one to go, shares pooled: goal_recog - attention_belief | +0.195 | 862 | [+0.174, +0.215] | [+0.174, +0.218] | 10 / 0 / 0 | +0.160 | +0.262 | 74-97 |
| sqlshare, one to go, shares pooled: goal_recog - attention_belief | +0.030 | 332 | [-0.001, +0.062] | [+0.005, +0.055] | 7 / 3 / 0 | -0.033 | +0.091 | 24-46 |
| rda, one to go, shares pooled: goal_recog - attention_belief | +0.124 | 498 | [+0.096, +0.151] | [+0.096, +0.151] | 10 / 0 / 0 | +0.049 | +0.181 | 42-59 |
| react_ida, one to go, shares pooled: goal_recog - attention_belief | -0.408 | 505 | [-0.448, -0.372] | [-0.433, -0.384] | 10 / 0 / 0 | -0.477 | -0.350 | 39-57 |
| trivago, one to go, shares pooled: goal_recog - attention_belief | +0.117 | 490 | [+0.090, +0.148] | [+0.080, +0.155] | 10 / 0 / 0 | +0.027 | +0.231 | 35-56 |

Per-seed value (eligible sessions):

| estimate | 180 | 181 | 182 | 183 | 184 | 185 | 186 | 187 | 188 | 189 |
|---|---|---|---|---|---|---|---|---|---|---|
| esw, two to go, shares pooled: goal_recog - insight_global | +0.143 (77) | +0.071 (84) | +0.102 (89) | +0.126 (89) | +0.140 (76) | +0.231 (100) | +0.154 (95) | +0.129 (88) | -0.031 (94) | +0.179 (97) |
| sqlshare, two to go, shares pooled: goal_recog - insight_global | -0.097 (27) | -0.051 (29) | +0.006 (34) | +0.018 (30) | +0.038 (32) | +0.131 (46) | +0.016 (40) | -0.002 (33) | -0.152 (32) | +0.018 (46) |
| rda, two to go, shares pooled: goal_recog - insight_global | -0.003 (59) | -0.077 (48) | -0.095 (61) | -0.017 (55) | -0.008 (42) | +0.058 (55) | +0.003 (53) | -0.032 (62) | -0.135 (61) | +0.016 (61) |
| react_ida, two to go, shares pooled: goal_recog - insight_global | -0.082 (55) | -0.063 (55) | -0.050 (61) | -0.037 (56) | +0.012 (51) | +0.070 (63) | -0.013 (66) | +0.006 (52) | -0.146 (62) | +0.001 (65) |
| trivago, two to go, shares pooled: goal_recog - insight_global | -0.024 (47) | -0.096 (52) | -0.100 (57) | -0.014 (55) | +0.008 (47) | +0.027 (57) | -0.004 (55) | +0.034 (62) | -0.166 (54) | +0.053 (61) |
| esw, one to go, shares pooled: goal_recog - attention_belief | +0.262 (74) | +0.233 (83) | +0.160 (87) | +0.253 (84) | +0.161 (74) | +0.165 (97) | +0.198 (91) | +0.184 (85) | +0.164 (92) | +0.180 (95) |
| sqlshare, one to go, shares pooled: goal_recog - attention_belief | +0.077 (24) | -0.017 (28) | -0.022 (32) | +0.036 (29) | +0.068 (31) | +0.026 (41) | +0.003 (40) | +0.091 (32) | -0.033 (29) | +0.065 (46) |
| rda, one to go, shares pooled: goal_recog - attention_belief | +0.148 (43) | +0.181 (49) | +0.169 (48) | +0.107 (49) | +0.095 (42) | +0.089 (59) | +0.049 (53) | +0.180 (50) | +0.079 (51) | +0.151 (54) |
| react_ida, one to go, shares pooled: goal_recog - attention_belief | -0.350 (45) | -0.435 (49) | -0.397 (54) | -0.358 (53) | -0.366 (51) | -0.469 (57) | -0.421 (56) | -0.477 (39) | -0.394 (50) | -0.419 (51) |
| trivago, one to go, shares pooled: goal_recog - attention_belief | +0.045 (43) | +0.138 (44) | +0.140 (46) | +0.162 (49) | +0.121 (35) | +0.052 (55) | +0.121 (56) | +0.231 (55) | +0.131 (55) | +0.027 (52) |

**Run 3**

| estimate | pooled | n | session 95% CI | seed-bootstrap 95% CI | seeds same / opposite / zero | seed min | seed max | sessions per seed |
|---|---|---|---|---|---|---|---|---|
| esw, two to go, beta=0.0: goal_recog - insight_global | -0.092 | 294 | [-0.126, -0.060] | [-0.124, -0.062] | 9 / 0 / 1 | -0.161 | +0.000 | 21-37 |
| esw, two to go, beta=inf: goal_recog - insight_global | +0.469 | 294 | [+0.418, +0.518] | [+0.420, +0.513] | 10 / 0 / 0 | +0.339 | +0.578 | 21-37 |
| esw, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.562 | 588 | [+0.503, +0.623] | [+0.524, +0.595] | 10 / 0 / 0 | +0.441 | +0.645 | 42-74 |
| sqlshare, two to go, beta=0.0: goal_recog - insight_global | -0.092 | 120 | [-0.142, -0.042] | [-0.171, -0.027] | 5 / 0 / 5 | -0.364 | +0.000 | 6-17 |
| sqlshare, two to go, beta=inf: goal_recog - insight_global | +0.159 | 119 | [+0.078, +0.236] | [+0.037, +0.255] | 8 / 2 / 0 | -0.251 | +0.411 | 6-17 |
| sqlshare, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.251 | 239 | [+0.160, +0.352] | [+0.176, +0.340] | 10 / 0 / 0 | +0.083 | +0.554 | 12-34 |
| rda, two to go, beta=0.0: goal_recog - insight_global | -0.052 | 173 | [-0.087, -0.023] | [-0.096, -0.017] | 5 / 0 / 5 | -0.200 | +0.000 | 14-23 |
| rda, two to go, beta=inf: goal_recog - insight_global | +0.039 | 182 | [-0.015, +0.093] | [-0.021, +0.093] | 6 / 4 / 0 | -0.106 | +0.183 | 10-23 |
| rda, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.091 | 355 | [+0.029, +0.154] | [+0.060, +0.121] | 10 / 0 / 0 | +0.008 | +0.183 | 24-44 |
| react_ida, two to go, beta=0.0: goal_recog - insight_global | -0.075 | 190 | [-0.113, -0.040] | [-0.105, -0.043] | 8 / 0 / 2 | -0.150 | +0.000 | 10-24 |
| react_ida, two to go, beta=inf: goal_recog - insight_global | +0.114 | 190 | [+0.058, +0.174] | [+0.050, +0.181] | 9 / 1 / 0 | -0.048 | +0.351 | 14-24 |
| react_ida, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.189 | 380 | [+0.121, +0.256] | [+0.124, +0.248] | 10 / 0 / 0 | +0.001 | +0.351 | 24-47 |
| trivago, two to go, beta=0.0: goal_recog - insight_global | -0.071 | 181 | [-0.110, -0.038] | [-0.108, -0.043] | 9 / 0 / 1 | -0.190 | +0.000 | 12-23 |
| trivago, two to go, beta=inf: goal_recog - insight_global | -0.006 | 183 | [-0.057, +0.041] | [-0.049, +0.041] | 6 / 4 / 0 | -0.091 | +0.116 | 13-21 |
| trivago, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.065 | 364 | [+0.002, +0.125] | [+0.015, +0.120] | 7 / 3 / 0 | -0.033 | +0.216 | 25-44 |

Per-seed value (eligible sessions):

| estimate | 190 | 191 | 192 | 193 | 194 | 195 | 196 | 197 | 198 | 199 |
|---|---|---|---|---|---|---|---|---|---|---|
| esw, two to go, beta=0.0: goal_recog - insight_global | -0.161 (31) | +0.000 (26) | -0.143 (28) | -0.067 (30) | -0.032 (31) | -0.043 (31) | -0.143 (28) | -0.124 (31) | -0.143 (21) | -0.081 (37) |
| esw, two to go, beta=inf: goal_recog - insight_global | +0.339 (31) | +0.441 (26) | +0.383 (28) | +0.578 (30) | +0.521 (31) | +0.499 (31) | +0.450 (28) | +0.428 (31) | +0.462 (21) | +0.559 (37) |
| esw, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.500 (62) | +0.441 (52) | +0.526 (56) | +0.645 (60) | +0.553 (62) | +0.542 (62) | +0.593 (56) | +0.551 (62) | +0.605 (42) | +0.639 (74) |
| sqlshare, two to go, beta=0.0: goal_recog - insight_global | -0.364 (11) | +0.000 (9) | -0.091 (11) | +0.000 (13) | +0.000 (14) | +0.000 (10) | -0.143 (14) | -0.200 (15) | -0.167 (6) | +0.000 (17) |
| sqlshare, two to go, beta=inf: goal_recog - insight_global | -0.251 (11) | +0.142 (9) | +0.243 (10) | +0.234 (13) | +0.170 (14) | +0.307 (10) | +0.411 (14) | +0.050 (15) | -0.083 (6) | +0.205 (17) |
| sqlshare, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.112 (22) | +0.142 (18) | +0.334 (21) | +0.234 (26) | +0.170 (28) | +0.307 (20) | +0.554 (28) | +0.250 (30) | +0.083 (12) | +0.205 (34) |
| rda, two to go, beta=0.0: goal_recog - insight_global | -0.059 (17) | +0.000 (15) | -0.200 (15) | +0.000 (21) | +0.000 (16) | -0.043 (23) | -0.071 (14) | -0.158 (19) | +0.000 (14) | +0.000 (19) |
| rda, two to go, beta=inf: goal_recog - insight_global | -0.051 (18) | +0.183 (15) | -0.082 (20) | +0.091 (22) | +0.129 (19) | +0.116 (21) | -0.016 (16) | -0.106 (18) | +0.050 (10) | +0.073 (23) |
| rda, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.008 (35) | +0.183 (30) | +0.118 (35) | +0.091 (43) | +0.129 (35) | +0.159 (44) | +0.055 (30) | +0.052 (37) | +0.050 (24) | +0.073 (42) |
| react_ida, two to go, beta=0.0: goal_recog - insight_global | -0.150 (20) | +0.000 (17) | -0.125 (16) | -0.076 (23) | -0.034 (22) | -0.111 (18) | -0.039 (17) | -0.130 (23) | +0.000 (10) | -0.042 (24) |
| react_ida, two to go, beta=inf: goal_recog - insight_global | +0.075 (19) | +0.351 (17) | -0.048 (23) | +0.155 (21) | +0.115 (17) | +0.147 (19) | +0.204 (16) | +0.155 (24) | +0.001 (14) | +0.021 (20) |
| react_ida, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.225 (39) | +0.351 (34) | +0.077 (39) | +0.231 (44) | +0.149 (39) | +0.258 (37) | +0.243 (33) | +0.285 (47) | +0.001 (24) | +0.063 (44) |
| trivago, two to go, beta=0.0: goal_recog - insight_global | -0.190 (21) | +0.000 (19) | -0.077 (13) | -0.067 (15) | -0.045 (22) | -0.050 (20) | -0.062 (16) | -0.100 (20) | -0.083 (12) | -0.038 (23) |
| trivago, two to go, beta=inf: goal_recog - insight_global | -0.023 (19) | +0.103 (18) | -0.061 (15) | +0.076 (16) | -0.048 (21) | +0.019 (21) | -0.091 (21) | +0.116 (18) | -0.065 (13) | -0.071 (21) |
| trivago, two to go, beta contrast (inf - 0): goal_recog - insight_global | +0.168 (40) | +0.103 (37) | +0.016 (28) | +0.142 (31) | -0.002 (43) | +0.069 (41) | -0.029 (37) | +0.216 (38) | +0.019 (25) | -0.033 (44) |

**Run 4**

| estimate | pooled | n | session 95% CI | seed-bootstrap 95% CI | seeds same / opposite / zero | seed min | seed max | sessions per seed |
|---|---|---|---|---|---|---|---|---|
| two to go, off: d = goal_recog - insight_global (hit_active) | +0.211 | 308 | [+0.167, +0.260] | [+0.173, +0.243] | 10 / 0 / 0 | +0.107 | +0.280 | 23-37 |
| two to go, gamma 1 unrelated: d = goal_recog - insight_global (hit_active) | -0.068 | 317 | [-0.083, -0.053] | [-0.108, -0.031] | 8 / 2 / 0 | -0.165 | +0.014 | 25-37 |
| two to go, dial contrast (gamma 1 unrelated - off), paired by session | -0.280 | 307 | [-0.327, -0.232] | [-0.313, -0.244] | 10 / 0 / 0 | -0.359 | -0.169 | 23-37 |
| one to go, off: d = goal_recog - insight_global (hit_active) | +0.166 | 251 | [+0.111, +0.218] | [+0.132, +0.201] | 10 / 0 / 0 | +0.081 | +0.283 | 16-31 |
| one to go, gamma 1 unrelated: d = goal_recog - insight_global (hit_active) | -0.068 | 267 | [-0.084, -0.053] | [-0.104, -0.032] | 8 / 1 / 1 | -0.161 | +0.013 | 20-31 |
| one to go, dial contrast (gamma 1 unrelated - off), paired by session | -0.234 | 251 | [-0.288, -0.182] | [-0.261, -0.211] | 10 / 0 / 0 | -0.322 | -0.179 | 16-31 |

Per-seed value (eligible sessions):

| estimate | 200 | 201 | 202 | 203 | 204 | 205 | 206 | 207 | 208 | 209 |
|---|---|---|---|---|---|---|---|---|---|---|
| two to go, off: d = goal_recog - insight_global (hit_active) | +0.240 (29) | +0.260 (34) | +0.107 (23) | +0.212 (27) | +0.280 (26) | +0.112 (33) | +0.272 (37) | +0.178 (31) | +0.244 (34) | +0.182 (34) |
| two to go, gamma 1 unrelated: d = goal_recog - insight_global (hit_active) | -0.129 (30) | -0.079 (34) | -0.122 (25) | -0.012 (28) | +0.014 (28) | -0.152 (33) | -0.018 (37) | -0.165 (31) | -0.045 (35) | +0.012 (36) |
| two to go, dial contrast (gamma 1 unrelated - off), paired by session | -0.359 (29) | -0.339 (34) | -0.226 (23) | -0.225 (27) | -0.265 (26) | -0.273 (32) | -0.290 (37) | -0.343 (31) | -0.291 (34) | -0.169 (34) |
| one to go, off: d = goal_recog - insight_global (hit_active) | +0.125 (27) | +0.132 (31) | +0.100 (16) | +0.175 (21) | +0.211 (20) | +0.183 (29) | +0.200 (28) | +0.081 (26) | +0.154 (26) | +0.283 (27) |
| one to go, gamma 1 unrelated: d = goal_recog - insight_global (hit_active) | -0.122 (29) | -0.096 (31) | -0.084 (20) | -0.011 (23) | +0.000 (22) | -0.140 (30) | -0.014 (30) | -0.161 (27) | -0.041 (26) | +0.013 (29) |
| one to go, dial contrast (gamma 1 unrelated - off), paired by session | -0.250 (27) | -0.228 (31) | -0.203 (16) | -0.179 (21) | -0.211 (20) | -0.322 (29) | -0.212 (28) | -0.237 (26) | -0.195 (26) | -0.269 (27) |


## B. Eligible sessions

A prefix is eligible in runs 2-4 when it has at least one observed step and at least two steps
before the session's end (`gp_eval.window`: end = the arrival step if the session arrives, else its
last step). Runs 2-3 score directed sessions whether they arrive or not. Run 4's `hit_active` scores
every prefix with an active goal, so undirected sessions that adopt a goal contribute (column
`contributing_undirected`). CSV: `B_eligible_runs234.csv`, `B_eligible_run2_pooled.csv`,
`B_eligible_run1.csv`.

Run 1's arrival filter, exactly as `run.verdicts` applies it: `sharing == 'unique'`, the session has
a target, `arrived` is true (sessions that never arrive are dropped), and the prefix has
`observed >= 1` and `steps_before = arrival - observed >= 2`. Prefixes are stored only up to the
step before arrival. For G1 at beta-hat, `unique`: 280 sessions were generated (28 per seed), 240
have a target, 229 of those arrive and 11 never do. All 229 arrive at step 3 or later, so each has
at least one eligible prefix: the n of 229 is every arriving session, and the 11 non-arriving
sessions are the only ones left out.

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


## C. Goal switching, time order (run 4)

Order of events within step t >= 1 (`process_sim.ProcessAnalyst._run_dials`; step 0 is the start
state): (1) an anomaly at the current display may be adopted (alpha cells only; recorded at t - 1,
before the action); (2) step t's action is drawn and chosen under the goal active at that moment;
(3) arrival at that goal is checked; (4) gain, stop rule, budget; (5) the goal switch is drawn with
probability gamma, and a new goal is recorded as active after step t. The step's action was
therefore generated under the old goal. `run._dial_session.active(L)` returns the last goal change
with t <= L, so the prefix with observed steps 0..L is scored against the goal active after step L,
including a switch drawn right after it.

With t0 the step after which the scored goal became active (0 for the initial goal), k = L - t0 is
the number of observed actions generated under the scored goal. The definition in the request is
right: k = 0 means the goal switched right after the last observed step and no observed action was
generated under it; k = 1 means exactly one was. Two additions: an initial goal never has k = 0 on a
scored prefix (scoring needs one observed step, and its start state is visible at L = 0); and the
two arms start the analyst with respect to the initial goal only (from nothing at two to go, inside
its context at one to go), while an unrelated switch draws any other plant uniformly, whatever the
current state. The second pair of tables below therefore splits each k by whether the scored goal is
the initial one or one adopted by a switch.

The scored-session files hold per-prefix records only (the per-step goal is not stored), so spells
are rebuilt from the per-prefix `goal` column; in all 14 cells the number of goal changes equals the
stored `n_switches` in every session (last table). CSV: `C_by_k.csv`, `C_by_k_spell_type.csv`,
`C_k0_share.csv`, `C_checks.csv`.

Bins with no scored prefix are left out of the tables below (at gamma 1 every scored prefix has k = 0; an initial goal never has k = 0). "spells scored" = distinct goal spells with a scored prefix in the bin; "spells lasting >= k" = distinct goal spells whose stored prefixes reach that k, scored or not. The interval is a session-clustered bootstrap (2,000 resamples of the cell's scored sessions, seed 0).

Share of scored prefixes with k = 0 (and k <= 1):

| arm | cell | scored_prefixes | k0_prefixes | k0_share | k_le_1_share | sessions |
|---|---|---|---|---|---|---|
| two to go | off (no switch) | 2794 | 0 | 0.000 | 0.110 | 308 |
| two to go | gamma .1 U | 2999 | 293 | 0.098 | 0.274 | 308 |
| two to go | gamma .25 U | 3154 | 829 | 0.263 | 0.511 | 308 |
| two to go | gamma .65 U | 3591 | 2337 | 0.651 | 0.887 | 314 |
| two to go | gamma 1 U | 3792 | 3792 | 1.000 | 1.000 | 317 |
| two to go | gamma .25 R | 2943 | 747 | 0.254 | 0.504 | 308 |
| two to go | gamma 1 R | 3191 | 3191 | 1.000 | 1.000 | 315 |
| one to go | off (no switch) | 2011 | 0 | 0.000 | 0.125 | 251 |
| one to go | gamma .1 U | 2288 | 217 | 0.095 | 0.274 | 251 |
| one to go | gamma .25 U | 2553 | 656 | 0.257 | 0.503 | 253 |
| one to go | gamma .65 U | 2976 | 1912 | 0.642 | 0.887 | 261 |
| one to go | gamma 1 U | 3225 | 3225 | 1.000 | 1.000 | 267 |
| one to go | gamma .25 R | 2241 | 574 | 0.256 | 0.506 | 253 |
| one to go | gamma 1 R | 2641 | 2641 | 1.000 | 1.000 | 267 |

**two to go**: hit@5 against the active goal by k (prefix-level means)

| cell | k | scored prefixes | sessions | spells scored | spells lasting >= k | goal_recog [95% CI] | insight_global | attention_belief |
|---|---|---|---|---|---|---|---|---|
| off (no switch) | 1 | 308 | 308 | 308 | 321 | 0.218 [0.172, 0.263] | 0.084 | 0.172 |
| off (no switch) | 2 | 289 | 289 | 289 | 310 | 0.277 [0.228, 0.329] | 0.083 | 0.197 |
| off (no switch) | 3 | 269 | 269 | 269 | 295 | 0.283 [0.231, 0.337] | 0.086 | 0.190 |
| off (no switch) | 4 | 251 | 251 | 251 | 279 | 0.303 [0.247, 0.363] | 0.092 | 0.179 |
| off (no switch) | 5+ | 1677 | 228 | 228 | 258 | 0.353 [0.296, 0.413] | 0.075 | 0.234 |
| gamma .1 U | 0 | 293 | 167 | 293 | 660 | 0.031 [0.013, 0.052] | 0.089 | 0.003 |
| gamma .1 U | 1 | 528 | 308 | 528 | 586 | 0.161 [0.132, 0.191] | 0.080 | 0.129 |
| gamma .1 U | 2 | 447 | 285 | 447 | 499 | 0.206 [0.171, 0.243] | 0.078 | 0.148 |
| gamma .1 U | 3 | 377 | 260 | 377 | 425 | 0.223 [0.182, 0.265] | 0.074 | 0.164 |
| gamma .1 U | 4 | 304 | 229 | 304 | 352 | 0.243 [0.196, 0.294] | 0.076 | 0.151 |
| gamma .1 U | 5+ | 1050 | 198 | 245 | 289 | 0.281 [0.230, 0.335] | 0.066 | 0.191 |
| gamma .25 U | 0 | 829 | 258 | 829 | 1261 | 0.027 [0.015, 0.039] | 0.075 | 0.000 |
| gamma .25 U | 1 | 784 | 307 | 784 | 893 | 0.117 [0.096, 0.139] | 0.080 | 0.098 |
| gamma .25 U | 2 | 522 | 269 | 522 | 613 | 0.163 [0.132, 0.194] | 0.084 | 0.113 |
| gamma .25 U | 3 | 351 | 224 | 351 | 418 | 0.211 [0.171, 0.251] | 0.083 | 0.140 |
| gamma .25 U | 4 | 225 | 171 | 225 | 272 | 0.231 [0.175, 0.287] | 0.080 | 0.169 |
| gamma .25 U | 5+ | 443 | 131 | 155 | 191 | 0.235 [0.175, 0.297] | 0.079 | 0.183 |
| gamma .65 U | 0 | 2337 | 308 | 2337 | 3042 | 0.017 [0.012, 0.023] | 0.080 | 0.003 |
| gamma .65 U | 1 | 849 | 288 | 849 | 998 | 0.107 [0.087, 0.129] | 0.066 | 0.095 |
| gamma .65 U | 2 | 262 | 181 | 262 | 304 | 0.103 [0.067, 0.143] | 0.061 | 0.092 |
| gamma .65 U | 3 | 95 | 77 | 95 | 110 | 0.179 [0.103, 0.264] | 0.032 | 0.063 |
| gamma .65 U | 4 | 29 | 28 | 29 | 37 | 0.379 [0.206, 0.565] | 0.000 | 0.138 |
| gamma .65 U | 5+ | 19 | 12 | 12 | 13 | 0.211 [0.000, 0.400] | 0.000 | 0.211 |
| gamma 1 U | 0 | 3792 | 317 | 3792 | 4739 | 0.014 [0.010, 0.018] | 0.078 | 0.003 |
| gamma .25 R | 0 | 747 | 253 | 747 | 1190 | 0.094 [0.071, 0.116] | 0.082 | 0.041 |
| gamma .25 R | 1 | 735 | 303 | 735 | 841 | 0.176 [0.150, 0.202] | 0.078 | 0.131 |
| gamma .25 R | 2 | 493 | 262 | 493 | 573 | 0.219 [0.180, 0.257] | 0.083 | 0.152 |
| gamma .25 R | 3 | 326 | 214 | 326 | 390 | 0.252 [0.203, 0.298] | 0.074 | 0.163 |
| gamma .25 R | 4 | 210 | 160 | 210 | 256 | 0.276 [0.213, 0.337] | 0.086 | 0.148 |
| gamma .25 R | 5+ | 432 | 119 | 142 | 172 | 0.294 [0.222, 0.370] | 0.095 | 0.185 |
| gamma 1 R | 0 | 3191 | 315 | 3191 | 4067 | 0.082 [0.072, 0.094] | 0.086 | 0.057 |

**one to go**: hit@5 against the active goal by k (prefix-level means)

| cell | k | scored prefixes | sessions | spells scored | spells lasting >= k | goal_recog [95% CI] | insight_global | attention_belief |
|---|---|---|---|---|---|---|---|---|
| off (no switch) | 1 | 251 | 251 | 251 | 270 | 0.267 [0.215, 0.323] | 0.096 | 0.418 |
| off (no switch) | 2 | 222 | 222 | 222 | 254 | 0.333 [0.269, 0.396] | 0.090 | 0.477 |
| off (no switch) | 3 | 202 | 202 | 202 | 227 | 0.252 [0.195, 0.312] | 0.099 | 0.356 |
| off (no switch) | 4 | 178 | 178 | 178 | 211 | 0.191 [0.135, 0.249] | 0.101 | 0.343 |
| off (no switch) | 5+ | 1158 | 155 | 155 | 187 | 0.195 [0.144, 0.250] | 0.039 | 0.285 |
| gamma .1 U | 0 | 217 | 119 | 217 | 573 | 0.032 [0.009, 0.059] | 0.092 | 0.000 |
| gamma .1 U | 1 | 411 | 250 | 411 | 461 | 0.200 [0.164, 0.242] | 0.092 | 0.280 |
| gamma .1 U | 2 | 338 | 220 | 338 | 385 | 0.251 [0.206, 0.301] | 0.089 | 0.299 |
| gamma .1 U | 3 | 285 | 198 | 285 | 325 | 0.249 [0.200, 0.302] | 0.098 | 0.263 |
| gamma .1 U | 4 | 226 | 168 | 226 | 275 | 0.204 [0.154, 0.257] | 0.106 | 0.239 |
| gamma .1 U | 5+ | 811 | 141 | 179 | 220 | 0.255 [0.193, 0.324] | 0.068 | 0.226 |
| gamma .25 U | 0 | 656 | 197 | 656 | 1066 | 0.032 [0.020, 0.046] | 0.073 | 0.005 |
| gamma .25 U | 1 | 629 | 249 | 629 | 730 | 0.137 [0.112, 0.165] | 0.086 | 0.175 |
| gamma .25 U | 2 | 420 | 208 | 420 | 501 | 0.183 [0.148, 0.223] | 0.083 | 0.198 |
| gamma .25 U | 3 | 286 | 174 | 286 | 337 | 0.196 [0.152, 0.245] | 0.084 | 0.168 |
| gamma .25 U | 4 | 185 | 134 | 185 | 225 | 0.178 [0.128, 0.234] | 0.086 | 0.146 |
| gamma .25 U | 5+ | 377 | 99 | 124 | 159 | 0.271 [0.185, 0.363] | 0.114 | 0.215 |
| gamma .65 U | 0 | 1912 | 250 | 1912 | 2547 | 0.019 [0.013, 0.026] | 0.084 | 0.007 |
| gamma .65 U | 1 | 728 | 237 | 728 | 854 | 0.087 [0.067, 0.107] | 0.073 | 0.122 |
| gamma .65 U | 2 | 220 | 141 | 220 | 255 | 0.109 [0.069, 0.154] | 0.059 | 0.168 |
| gamma .65 U | 3 | 76 | 62 | 76 | 91 | 0.145 [0.068, 0.233] | 0.039 | 0.132 |
| gamma .65 U | 4 | 24 | 23 | 24 | 29 | 0.167 [0.036, 0.318] | 0.000 | 0.042 |
| gamma .65 U | 5+ | 16 | 9 | 9 | 10 | 0.250 [0.000, 0.571] | 0.000 | 0.062 |
| gamma 1 U | 0 | 3225 | 267 | 3225 | 4069 | 0.018 [0.013, 0.023] | 0.079 | 0.012 |
| gamma .25 R | 0 | 574 | 195 | 574 | 985 | 0.082 [0.060, 0.105] | 0.091 | 0.084 |
| gamma .25 R | 1 | 560 | 247 | 560 | 662 | 0.150 [0.122, 0.184] | 0.084 | 0.230 |
| gamma .25 R | 2 | 373 | 205 | 373 | 439 | 0.231 [0.187, 0.276] | 0.078 | 0.255 |
| gamma .25 R | 3 | 244 | 164 | 244 | 290 | 0.189 [0.142, 0.244] | 0.086 | 0.230 |
| gamma .25 R | 4 | 164 | 123 | 164 | 199 | 0.171 [0.112, 0.236] | 0.091 | 0.171 |
| gamma .25 R | 5+ | 326 | 87 | 105 | 139 | 0.279 [0.182, 0.385] | 0.101 | 0.267 |
| gamma 1 R | 0 | 2641 | 267 | 2641 | 3416 | 0.086 [0.073, 0.098] | 0.078 | 0.120 |

**two to go**, split by whether the scored goal is the session's initial goal or one adopted by a switch

| cell | spell | k | scored prefixes | sessions | spells scored | spells lasting >= k | goal_recog [95% CI] | insight_global | attention_belief |
|---|---|---|---|---|---|---|---|---|---|
| off (no switch) | initial goal | 1 | 308 | 308 | 308 | 321 | 0.218 [0.172, 0.263] | 0.084 | 0.172 |
| off (no switch) | initial goal | 2 | 289 | 289 | 289 | 310 | 0.277 [0.228, 0.329] | 0.083 | 0.197 |
| off (no switch) | initial goal | 3 | 269 | 269 | 269 | 295 | 0.283 [0.231, 0.337] | 0.086 | 0.190 |
| off (no switch) | initial goal | 4 | 251 | 251 | 251 | 279 | 0.303 [0.247, 0.363] | 0.092 | 0.179 |
| off (no switch) | initial goal | 5+ | 1677 | 228 | 228 | 258 | 0.353 [0.296, 0.413] | 0.075 | 0.234 |
| gamma .1 U | initial goal | 1 | 287 | 287 | 287 | 299 | 0.216 [0.172, 0.262] | 0.077 | 0.164 |
| gamma .1 U | initial goal | 2 | 244 | 244 | 244 | 263 | 0.283 [0.228, 0.340] | 0.074 | 0.189 |
| gamma .1 U | initial goal | 3 | 207 | 207 | 207 | 228 | 0.295 [0.233, 0.360] | 0.068 | 0.184 |
| gamma .1 U | initial goal | 4 | 170 | 170 | 170 | 189 | 0.306 [0.238, 0.380] | 0.076 | 0.153 |
| gamma .1 U | initial goal | 5+ | 579 | 135 | 135 | 154 | 0.340 [0.267, 0.415] | 0.062 | 0.216 |
| gamma .1 U | after a switch | 0 | 293 | 167 | 293 | 339 | 0.031 [0.013, 0.052] | 0.089 | 0.003 |
| gamma .1 U | after a switch | 1 | 241 | 155 | 241 | 287 | 0.095 [0.060, 0.132] | 0.083 | 0.087 |
| gamma .1 U | after a switch | 2 | 203 | 144 | 203 | 236 | 0.113 [0.072, 0.155] | 0.084 | 0.099 |
| gamma .1 U | after a switch | 3 | 170 | 129 | 170 | 197 | 0.135 [0.085, 0.185] | 0.082 | 0.141 |
| gamma .1 U | after a switch | 4 | 134 | 110 | 134 | 163 | 0.164 [0.104, 0.227] | 0.075 | 0.149 |
| gamma .1 U | after a switch | 5+ | 471 | 92 | 110 | 135 | 0.208 [0.141, 0.279] | 0.070 | 0.161 |
| gamma .25 U | initial goal | 1 | 237 | 237 | 237 | 247 | 0.219 [0.170, 0.275] | 0.072 | 0.165 |
| gamma .25 U | initial goal | 2 | 161 | 161 | 161 | 172 | 0.267 [0.203, 0.333] | 0.062 | 0.155 |
| gamma .25 U | initial goal | 3 | 111 | 111 | 111 | 123 | 0.333 [0.246, 0.420] | 0.054 | 0.189 |
| gamma .25 U | initial goal | 4 | 68 | 68 | 68 | 76 | 0.338 [0.230, 0.455] | 0.059 | 0.162 |
| gamma .25 U | initial goal | 5+ | 116 | 43 | 43 | 54 | 0.328 [0.200, 0.468] | 0.009 | 0.216 |
| gamma .25 U | after a switch | 0 | 829 | 258 | 829 | 940 | 0.027 [0.015, 0.039] | 0.075 | 0.000 |
| gamma .25 U | after a switch | 1 | 547 | 238 | 547 | 646 | 0.073 [0.053, 0.094] | 0.084 | 0.069 |
| gamma .25 U | after a switch | 2 | 361 | 206 | 361 | 441 | 0.116 [0.085, 0.151] | 0.094 | 0.094 |
| gamma .25 U | after a switch | 3 | 240 | 166 | 240 | 295 | 0.154 [0.110, 0.199] | 0.096 | 0.117 |
| gamma .25 U | after a switch | 4 | 157 | 126 | 157 | 196 | 0.185 [0.128, 0.248] | 0.089 | 0.172 |
| gamma .25 U | after a switch | 5+ | 327 | 98 | 112 | 137 | 0.202 [0.134, 0.272] | 0.104 | 0.171 |
| gamma .65 U | initial goal | 1 | 118 | 118 | 118 | 122 | 0.254 [0.179, 0.330] | 0.059 | 0.178 |
| gamma .65 U | initial goal | 2 | 44 | 44 | 44 | 46 | 0.250 [0.129, 0.385] | 0.068 | 0.205 |
| gamma .65 U | initial goal | 3 | 12 | 12 | 12 | 12 | 0.333 [0.083, 0.625] | 0.000 | 0.167 |
| gamma .65 U | initial goal | 4 | 6 | 6 | 6 | 7 | 0.667 [0.250, 1.000] | 0.000 | 0.333 |
| gamma .65 U | initial goal | 5+ | 4 | 2 | 2 | 3 | 0.000 [0.000, 0.000] | 0.000 | 0.000 |
| gamma .65 U | after a switch | 0 | 2337 | 308 | 2337 | 2721 | 0.017 [0.012, 0.023] | 0.080 | 0.003 |
| gamma .65 U | after a switch | 1 | 731 | 266 | 731 | 876 | 0.083 [0.064, 0.105] | 0.067 | 0.082 |
| gamma .65 U | after a switch | 2 | 218 | 149 | 218 | 258 | 0.073 [0.040, 0.112] | 0.060 | 0.069 |
| gamma .65 U | after a switch | 3 | 83 | 70 | 83 | 98 | 0.157 [0.080, 0.240] | 0.036 | 0.048 |
| gamma .65 U | after a switch | 4 | 23 | 23 | 23 | 30 | 0.304 [0.129, 0.500] | 0.000 | 0.087 |
| gamma .65 U | after a switch | 5+ | 15 | 10 | 10 | 10 | 0.267 [0.000, 0.500] | 0.000 | 0.267 |
| gamma 1 U | after a switch | 0 | 3792 | 317 | 3792 | 4418 | 0.014 [0.010, 0.018] | 0.078 | 0.003 |
| gamma .25 R | initial goal | 1 | 237 | 237 | 237 | 247 | 0.215 [0.166, 0.271] | 0.072 | 0.165 |
| gamma .25 R | initial goal | 2 | 161 | 161 | 161 | 172 | 0.255 [0.192, 0.319] | 0.062 | 0.155 |
| gamma .25 R | initial goal | 3 | 111 | 111 | 111 | 123 | 0.315 [0.229, 0.402] | 0.054 | 0.189 |
| gamma .25 R | initial goal | 4 | 68 | 68 | 68 | 76 | 0.338 [0.224, 0.459] | 0.059 | 0.162 |
| gamma .25 R | initial goal | 5+ | 116 | 43 | 43 | 54 | 0.284 [0.173, 0.404] | 0.009 | 0.216 |
| gamma .25 R | after a switch | 0 | 747 | 253 | 747 | 869 | 0.094 [0.071, 0.116] | 0.082 | 0.041 |
| gamma .25 R | after a switch | 1 | 498 | 228 | 498 | 594 | 0.157 [0.123, 0.189] | 0.080 | 0.114 |
| gamma .25 R | after a switch | 2 | 332 | 192 | 332 | 401 | 0.202 [0.155, 0.247] | 0.093 | 0.151 |
| gamma .25 R | after a switch | 3 | 215 | 148 | 215 | 267 | 0.219 [0.163, 0.273] | 0.084 | 0.149 |
| gamma .25 R | after a switch | 4 | 142 | 113 | 142 | 180 | 0.246 [0.174, 0.315] | 0.099 | 0.141 |
| gamma .25 R | after a switch | 5+ | 316 | 85 | 99 | 118 | 0.297 [0.207, 0.387] | 0.127 | 0.174 |
| gamma 1 R | after a switch | 0 | 3191 | 315 | 3191 | 3746 | 0.082 [0.072, 0.094] | 0.086 | 0.057 |

**one to go**, split by whether the scored goal is the session's initial goal or one adopted by a switch

| cell | spell | k | scored prefixes | sessions | spells scored | spells lasting >= k | goal_recog [95% CI] | insight_global | attention_belief |
|---|---|---|---|---|---|---|---|---|---|
| off (no switch) | initial goal | 1 | 251 | 251 | 251 | 270 | 0.267 [0.215, 0.323] | 0.096 | 0.418 |
| off (no switch) | initial goal | 2 | 222 | 222 | 222 | 254 | 0.333 [0.269, 0.396] | 0.090 | 0.477 |
| off (no switch) | initial goal | 3 | 202 | 202 | 202 | 227 | 0.252 [0.195, 0.312] | 0.099 | 0.356 |
| off (no switch) | initial goal | 4 | 178 | 178 | 178 | 211 | 0.191 [0.135, 0.249] | 0.101 | 0.343 |
| off (no switch) | initial goal | 5+ | 1158 | 155 | 155 | 187 | 0.195 [0.144, 0.250] | 0.039 | 0.285 |
| gamma .1 U | initial goal | 1 | 233 | 233 | 233 | 251 | 0.262 [0.210, 0.319] | 0.094 | 0.425 |
| gamma .1 U | initial goal | 2 | 189 | 189 | 189 | 216 | 0.333 [0.265, 0.402] | 0.090 | 0.492 |
| gamma .1 U | initial goal | 3 | 161 | 161 | 161 | 181 | 0.280 [0.214, 0.350] | 0.099 | 0.373 |
| gamma .1 U | initial goal | 4 | 131 | 131 | 131 | 152 | 0.214 [0.146, 0.286] | 0.099 | 0.336 |
| gamma .1 U | initial goal | 5+ | 422 | 101 | 101 | 121 | 0.254 [0.178, 0.332] | 0.052 | 0.306 |
| gamma .1 U | after a switch | 0 | 217 | 119 | 217 | 252 | 0.032 [0.009, 0.059] | 0.092 | 0.000 |
| gamma .1 U | after a switch | 1 | 178 | 111 | 178 | 210 | 0.118 [0.071, 0.170] | 0.090 | 0.090 |
| gamma .1 U | after a switch | 2 | 149 | 104 | 149 | 169 | 0.148 [0.086, 0.216] | 0.087 | 0.054 |
| gamma .1 U | after a switch | 3 | 124 | 95 | 124 | 144 | 0.210 [0.138, 0.289] | 0.097 | 0.121 |
| gamma .1 U | after a switch | 4 | 95 | 77 | 95 | 123 | 0.189 [0.109, 0.273] | 0.116 | 0.105 |
| gamma .1 U | after a switch | 5+ | 389 | 65 | 78 | 99 | 0.257 [0.151, 0.373] | 0.085 | 0.139 |
| gamma .25 U | initial goal | 1 | 190 | 190 | 190 | 205 | 0.237 [0.176, 0.302] | 0.089 | 0.426 |
| gamma .25 U | initial goal | 2 | 122 | 122 | 122 | 140 | 0.336 [0.254, 0.421] | 0.066 | 0.500 |
| gamma .25 U | initial goal | 3 | 82 | 82 | 82 | 95 | 0.280 [0.188, 0.384] | 0.073 | 0.354 |
| gamma .25 U | initial goal | 4 | 54 | 54 | 54 | 63 | 0.204 [0.103, 0.314] | 0.056 | 0.315 |
| gamma .25 U | initial goal | 5+ | 95 | 36 | 36 | 46 | 0.284 [0.157, 0.429] | 0.074 | 0.379 |
| gamma .25 U | after a switch | 0 | 656 | 197 | 656 | 745 | 0.032 [0.020, 0.046] | 0.073 | 0.005 |
| gamma .25 U | after a switch | 1 | 439 | 183 | 439 | 525 | 0.093 [0.070, 0.121] | 0.084 | 0.066 |
| gamma .25 U | after a switch | 2 | 298 | 156 | 298 | 361 | 0.121 [0.083, 0.163] | 0.091 | 0.074 |
| gamma .25 U | after a switch | 3 | 204 | 130 | 204 | 242 | 0.162 [0.112, 0.216] | 0.088 | 0.093 |
| gamma .25 U | after a switch | 4 | 131 | 98 | 131 | 162 | 0.168 [0.109, 0.233] | 0.099 | 0.076 |
| gamma .25 U | after a switch | 5+ | 282 | 72 | 88 | 113 | 0.266 [0.157, 0.384] | 0.128 | 0.160 |
| gamma .65 U | initial goal | 1 | 95 | 95 | 95 | 102 | 0.168 [0.098, 0.250] | 0.063 | 0.389 |
| gamma .65 U | initial goal | 2 | 30 | 30 | 30 | 36 | 0.367 [0.200, 0.536] | 0.033 | 0.600 |
| gamma .65 U | initial goal | 3 | 7 | 7 | 7 | 9 | 0.286 [0.000, 0.667] | 0.000 | 0.571 |
| gamma .65 U | initial goal | 4 | 3 | 3 | 3 | 4 | 0.333 [0.000, 1.000] | 0.000 | 0.333 |
| gamma .65 U | initial goal | 5+ | 4 | 2 | 2 | 3 | 0.000 [0.000, 0.000] | 0.000 | 0.000 |
| gamma .65 U | after a switch | 0 | 1912 | 250 | 1912 | 2226 | 0.019 [0.013, 0.026] | 0.084 | 0.007 |
| gamma .65 U | after a switch | 1 | 633 | 214 | 633 | 752 | 0.074 [0.054, 0.096] | 0.074 | 0.082 |
| gamma .65 U | after a switch | 2 | 190 | 120 | 190 | 219 | 0.068 [0.036, 0.106] | 0.063 | 0.100 |
| gamma .65 U | after a switch | 3 | 69 | 58 | 69 | 82 | 0.130 [0.056, 0.216] | 0.043 | 0.087 |
| gamma .65 U | after a switch | 4 | 21 | 21 | 21 | 25 | 0.143 [0.000, 0.308] | 0.000 | 0.000 |
| gamma .65 U | after a switch | 5+ | 12 | 7 | 7 | 7 | 0.333 [0.000, 0.667] | 0.000 | 0.083 |
| gamma 1 U | after a switch | 0 | 3225 | 267 | 3225 | 3748 | 0.018 [0.013, 0.023] | 0.079 | 0.012 |
| gamma .25 R | initial goal | 1 | 190 | 190 | 190 | 205 | 0.226 [0.168, 0.290] | 0.089 | 0.426 |
| gamma .25 R | initial goal | 2 | 122 | 122 | 122 | 140 | 0.344 [0.260, 0.427] | 0.066 | 0.500 |
| gamma .25 R | initial goal | 3 | 82 | 82 | 82 | 95 | 0.280 [0.188, 0.384] | 0.073 | 0.354 |
| gamma .25 R | initial goal | 4 | 54 | 54 | 54 | 63 | 0.204 [0.103, 0.314] | 0.056 | 0.315 |
| gamma .25 R | initial goal | 5+ | 95 | 36 | 36 | 46 | 0.263 [0.140, 0.414] | 0.074 | 0.379 |
| gamma .25 R | after a switch | 0 | 574 | 195 | 574 | 664 | 0.082 [0.060, 0.105] | 0.091 | 0.084 |
| gamma .25 R | after a switch | 1 | 370 | 173 | 370 | 457 | 0.111 [0.079, 0.146] | 0.081 | 0.130 |
| gamma .25 R | after a switch | 2 | 251 | 146 | 251 | 299 | 0.175 [0.129, 0.228] | 0.084 | 0.135 |
| gamma .25 R | after a switch | 3 | 162 | 117 | 162 | 195 | 0.142 [0.083, 0.205] | 0.093 | 0.167 |
| gamma .25 R | after a switch | 4 | 110 | 87 | 110 | 136 | 0.155 [0.082, 0.238] | 0.109 | 0.100 |
| gamma .25 R | after a switch | 5+ | 231 | 60 | 69 | 93 | 0.286 [0.158, 0.418] | 0.113 | 0.221 |
| gamma 1 R | after a switch | 0 | 2641 | 267 | 2641 | 3095 | 0.086 [0.073, 0.098] | 0.078 | 0.120 |

Consistency check (goal changes seen in the stored prefixes against the stored `n_switches`):

| arm | cell | goal_sessions | sessions_where_changes_differ_from_n_switches | switches_total | spells_total |
|---|---|---|---|---|---|
| two to go | off (no switch) | 321 | 0 | 0 | 321 |
| two to go | gamma .1 U | 321 | 0 | 339 | 660 |
| two to go | gamma .25 U | 321 | 0 | 940 | 1261 |
| two to go | gamma .65 U | 321 | 0 | 2721 | 3042 |
| two to go | gamma 1 U | 321 | 0 | 4418 | 4739 |
| two to go | gamma .25 R | 321 | 0 | 869 | 1190 |
| two to go | gamma 1 R | 321 | 0 | 3746 | 4067 |
| one to go | off (no switch) | 321 | 0 | 0 | 321 |
| one to go | gamma .1 U | 321 | 0 | 252 | 573 |
| one to go | gamma .25 U | 321 | 0 | 745 | 1066 |
| one to go | gamma .65 U | 321 | 0 | 2226 | 2547 |
| one to go | gamma 1 U | 321 | 0 | 3748 | 4069 |
| one to go | gamma .25 R | 321 | 0 | 664 | 985 |
| one to go | gamma 1 R | 321 | 0 | 3095 | 3416 |


## D. Sessions without a goal

Definitions are in `analysis_D.py`. FD = false-destination rate: the share of a no-goal session's
prefixes (observed >= 1) on which a top-5 candidate matches some plant, averaged within the session
and then across sessions. AUROC is `gp_eval.separation` as stored: P(top score of a goal session >
top score of a no-goal session). Where it is below .5, the no-goal sessions get the higher top
score. The session counts differ between the two measures because the AUROC needs a prefix in the
window. CSV: `D_nogoal_runs234.csv`, `D_nogoal_run1.csv`, `D_run1_selective.csv`.

In run 3 the no-goal sessions of a profile and arm are the same sessions at every beta (the other
methods' FD is identical across the beta cells), while `goal_recog`'s FD on them changes with beta;
its candidate pool includes the other sessions' endpoints (`recognition.py`), and those sessions do
change with beta.

**Run 2 (profiles)**: 21 of 40 rows have AUROC < .5 (range 0.214 to 0.574)

| arm | profile | share | no-goal sessions (false dest.) | FD goal_recog | FD insight_global | goal sessions (AUROC) | no-goal sessions (AUROC) | AUROC | 1 - AUROC | higher top score | median score, goal | median score, no goal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| two to go | esw | 0.250 | 460 | 0.095 | 0.913 | 140 | 460 | 0.574 | 0.426 | goal | 0.285 | 0.242 |
| two to go | esw | 0.500 | 300 | 0.127 | 0.900 | 299 | 300 | 0.548 | 0.452 | goal | 0.284 | 0.225 |
| two to go | esw | 0.750 | 150 | 0.156 | 0.933 | 450 | 150 | 0.526 | 0.474 | goal | 0.278 | 0.258 |
| two to go | rda | 0.250 | 460 | 0.031 | 0.913 | 93 | 280 | 0.214 | 0.786 | no goal | 0.041 | 0.110 |
| two to go | rda | 0.500 | 299 | 0.032 | 0.900 | 179 | 189 | 0.285 | 0.715 | no goal | 0.048 | 0.116 |
| two to go | rda | 0.750 | 150 | 0.028 | 0.933 | 285 | 99 | 0.304 | 0.696 | no goal | 0.053 | 0.110 |
| two to go | react_ida | 0.250 | 454 | 0.238 | 0.916 | 95 | 307 | 0.451 | 0.549 | no goal | 0.043 | 0.051 |
| two to go | react_ida | 0.500 | 297 | 0.277 | 0.902 | 196 | 201 | 0.485 | 0.515 | no goal | 0.053 | 0.059 |
| two to go | react_ida | 0.750 | 150 | 0.268 | 0.933 | 295 | 104 | 0.494 | 0.506 | no goal | 0.048 | 0.052 |
| two to go | sqlshare | 0.250 | 299 | 0.069 | 0.910 | 53 | 177 | 0.567 | 0.433 | goal | 0.047 | 0.030 |
| two to go | sqlshare | 0.500 | 207 | 0.110 | 0.899 | 115 | 121 | 0.525 | 0.475 | goal | 0.038 | 0.027 |
| two to go | sqlshare | 0.750 | 96 | 0.405 | 0.917 | 181 | 49 | 0.513 | 0.487 | goal | 0.028 | 0.032 |
| two to go | trivago | 0.250 | 450 | 0.063 | 0.913 | 80 | 280 | 0.502 | 0.498 | goal | 0.046 | 0.050 |
| two to go | trivago | 0.500 | 292 | 0.038 | 0.901 | 186 | 189 | 0.569 | 0.431 | goal | 0.068 | 0.042 |
| two to go | trivago | 0.750 | 147 | 0.116 | 0.939 | 281 | 88 | 0.534 | 0.466 | goal | 0.060 | 0.047 |
| two to go | esw | pooled | 910 | 0.116 | 0.912 | 889 | 910 | 0.548 | 0.452 | goal | 0.282 | 0.245 |
| two to go | rda | pooled | 909 | 0.031 | 0.912 | 557 | 568 | 0.285 | 0.715 | no goal | 0.047 | 0.112 |
| two to go | react_ida | pooled | 901 | 0.256 | 0.915 | 586 | 612 | 0.483 | 0.517 | no goal | 0.048 | 0.053 |
| two to go | sqlshare | pooled | 602 | 0.137 | 0.907 | 349 | 347 | 0.522 | 0.478 | goal | 0.035 | 0.030 |
| two to go | trivago | pooled | 889 | 0.064 | 0.913 | 547 | 557 | 0.539 | 0.461 | goal | 0.059 | 0.046 |
| one to go | esw | 0.250 | 460 | 0.198 | 0.913 | 135 | 460 | 0.542 | 0.458 | goal | 0.253 | 0.241 |
| one to go | esw | 0.500 | 300 | 0.235 | 0.900 | 291 | 300 | 0.526 | 0.474 | goal | 0.285 | 0.264 |
| one to go | esw | 0.750 | 150 | 0.246 | 0.933 | 436 | 150 | 0.525 | 0.475 | goal | 0.264 | 0.258 |
| one to go | rda | 0.250 | 460 | 0.190 | 0.913 | 74 | 280 | 0.333 | 0.667 | no goal | 0.081 | 0.125 |
| one to go | rda | 0.500 | 299 | 0.175 | 0.900 | 170 | 183 | 0.401 | 0.599 | no goal | 0.098 | 0.125 |
| one to go | rda | 0.750 | 150 | 0.192 | 0.933 | 254 | 87 | 0.430 | 0.570 | no goal | 0.125 | 0.125 |
| one to go | react_ida | 0.250 | 454 | 0.564 | 0.916 | 83 | 289 | 0.382 | 0.618 | no goal | 0.041 | 0.065 |
| one to go | react_ida | 0.500 | 297 | 0.602 | 0.902 | 169 | 190 | 0.383 | 0.617 | no goal | 0.039 | 0.076 |
| one to go | react_ida | 0.750 | 150 | 0.631 | 0.933 | 253 | 95 | 0.450 | 0.550 | no goal | 0.040 | 0.057 |
| one to go | sqlshare | 0.250 | 299 | 0.576 | 0.910 | 48 | 177 | 0.518 | 0.482 | goal | 0.042 | 0.042 |
| one to go | sqlshare | 0.500 | 207 | 0.626 | 0.899 | 111 | 121 | 0.489 | 0.511 | no goal | 0.043 | 0.042 |
| one to go | sqlshare | 0.750 | 96 | 0.637 | 0.917 | 173 | 49 | 0.484 | 0.516 | no goal | 0.036 | 0.038 |
| one to go | trivago | 0.250 | 450 | 0.509 | 0.913 | 78 | 274 | 0.461 | 0.539 | no goal | 0.108 | 0.125 |
| one to go | trivago | 0.500 | 292 | 0.514 | 0.901 | 154 | 190 | 0.523 | 0.477 | goal | 0.122 | 0.108 |
| one to go | trivago | 0.750 | 147 | 0.524 | 0.939 | 258 | 90 | 0.497 | 0.503 | no goal | 0.125 | 0.125 |
| one to go | esw | pooled | 910 | 0.218 | 0.912 | 862 | 910 | 0.529 | 0.471 | goal | 0.270 | 0.252 |
| one to go | rda | pooled | 909 | 0.185 | 0.912 | 498 | 550 | 0.414 | 0.586 | no goal | 0.108 | 0.125 |
| one to go | react_ida | pooled | 901 | 0.588 | 0.915 | 505 | 574 | 0.403 | 0.597 | no goal | 0.040 | 0.067 |
| one to go | sqlshare | pooled | 602 | 0.603 | 0.907 | 332 | 347 | 0.486 | 0.514 | no goal | 0.039 | 0.042 |
| one to go | trivago | pooled | 889 | 0.513 | 0.913 | 490 | 554 | 0.504 | 0.496 | goal | 0.125 | 0.124 |

**Run 3 (beta)**: 33 of 50 rows have AUROC < .5 (range 0.307 to 0.644)

| arm | profile | rationality | no-goal sessions (false dest.) | FD goal_recog | FD insight_global | goal sessions (AUROC) | no-goal sessions (AUROC) | AUROC | 1 - AUROC | higher top score | median score, goal | median score, no goal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| two to go | esw | 0.0 | 306 | 0.080 | 0.889 | 294 | 306 | 0.496 | 0.504 | no goal | 0.269 | 0.257 |
| two to go | esw | 1.0 | 306 | 0.065 | 0.889 | 294 | 306 | 0.464 | 0.536 | no goal | 0.225 | 0.256 |
| two to go | esw | 3.87 | 306 | 0.230 | 0.889 | 294 | 306 | 0.559 | 0.441 | goal | 0.327 | 0.243 |
| two to go | esw | inf | 306 | 0.297 | 0.889 | 294 | 306 | 0.644 | 0.356 | goal | 0.390 | 0.245 |
| two to go | esw | label | 306 | 0.130 | 0.889 | 294 | 306 | 0.535 | 0.465 | goal | 0.281 | 0.253 |
| two to go | rda | 0.0 | 306 | 0.015 | 0.889 | 173 | 194 | 0.479 | 0.521 | no goal | 0.087 | 0.092 |
| two to go | rda | 1.0 | 306 | 0.014 | 0.889 | 181 | 194 | 0.386 | 0.614 | no goal | 0.057 | 0.092 |
| two to go | rda | 3.87 | 306 | 0.028 | 0.889 | 178 | 194 | 0.307 | 0.693 | no goal | 0.045 | 0.092 |
| two to go | rda | inf | 306 | 0.025 | 0.889 | 182 | 194 | 0.341 | 0.659 | no goal | 0.050 | 0.091 |
| two to go | rda | label | 306 | 0.025 | 0.889 | 186 | 194 | 0.339 | 0.661 | no goal | 0.050 | 0.090 |
| two to go | react_ida | 0.0 | 305 | 0.156 | 0.889 | 190 | 202 | 0.467 | 0.533 | no goal | 0.051 | 0.059 |
| two to go | react_ida | 1.0 | 305 | 0.164 | 0.889 | 190 | 202 | 0.471 | 0.529 | no goal | 0.059 | 0.061 |
| two to go | react_ida | 3.87 | 305 | 0.364 | 0.889 | 189 | 202 | 0.528 | 0.472 | goal | 0.060 | 0.056 |
| two to go | react_ida | inf | 305 | 0.397 | 0.889 | 190 | 202 | 0.575 | 0.425 | goal | 0.066 | 0.049 |
| two to go | react_ida | label | 305 | 0.251 | 0.889 | 198 | 202 | 0.519 | 0.481 | goal | 0.063 | 0.059 |
| two to go | sqlshare | 0.0 | 207 | 0.104 | 0.894 | 120 | 123 | 0.505 | 0.495 | goal | 0.037 | 0.038 |
| two to go | sqlshare | 1.0 | 207 | 0.104 | 0.894 | 120 | 123 | 0.499 | 0.501 | no goal | 0.036 | 0.038 |
| two to go | sqlshare | 3.87 | 207 | 0.382 | 0.894 | 118 | 123 | 0.492 | 0.508 | no goal | 0.028 | 0.034 |
| two to go | sqlshare | inf | 207 | 0.396 | 0.894 | 119 | 123 | 0.492 | 0.508 | no goal | 0.031 | 0.038 |
| two to go | sqlshare | label | 207 | 0.131 | 0.894 | 120 | 123 | 0.482 | 0.518 | no goal | 0.031 | 0.038 |
| two to go | trivago | 0.0 | 305 | 0.032 | 0.889 | 181 | 201 | 0.498 | 0.502 | no goal | 0.067 | 0.061 |
| two to go | trivago | 1.0 | 305 | 0.032 | 0.889 | 181 | 201 | 0.504 | 0.496 | goal | 0.067 | 0.061 |
| two to go | trivago | 3.87 | 305 | 0.040 | 0.889 | 180 | 201 | 0.484 | 0.516 | no goal | 0.056 | 0.062 |
| two to go | trivago | inf | 305 | 0.112 | 0.889 | 183 | 201 | 0.509 | 0.491 | goal | 0.060 | 0.059 |
| two to go | trivago | label | 305 | 0.098 | 0.889 | 180 | 201 | 0.520 | 0.480 | goal | 0.065 | 0.059 |
| one to go | esw | 0.0 | 306 | 0.135 | 0.889 | 294 | 306 | 0.520 | 0.480 | goal | 0.268 | 0.253 |
| one to go | esw | 1.0 | 306 | 0.150 | 0.889 | 294 | 306 | 0.479 | 0.521 | no goal | 0.245 | 0.265 |
| one to go | esw | 3.87 | 306 | 0.266 | 0.889 | 281 | 306 | 0.512 | 0.488 | goal | 0.281 | 0.251 |
| one to go | esw | inf | 306 | 0.279 | 0.889 | 273 | 306 | 0.556 | 0.444 | goal | 0.357 | 0.257 |
| one to go | esw | label | 306 | 0.168 | 0.889 | 291 | 306 | 0.535 | 0.465 | goal | 0.302 | 0.259 |
| one to go | rda | 0.0 | 306 | 0.170 | 0.889 | 190 | 193 | 0.408 | 0.592 | no goal | 0.125 | 0.125 |
| one to go | rda | 1.0 | 306 | 0.168 | 0.889 | 189 | 193 | 0.406 | 0.594 | no goal | 0.124 | 0.125 |
| one to go | rda | 3.87 | 306 | 0.181 | 0.889 | 152 | 193 | 0.356 | 0.644 | no goal | 0.084 | 0.125 |
| one to go | rda | inf | 306 | 0.186 | 0.889 | 150 | 193 | 0.385 | 0.615 | no goal | 0.086 | 0.125 |
| one to go | rda | label | 306 | 0.185 | 0.889 | 167 | 193 | 0.437 | 0.563 | no goal | 0.117 | 0.125 |
| one to go | react_ida | 0.0 | 305 | 0.579 | 0.889 | 176 | 186 | 0.474 | 0.526 | no goal | 0.049 | 0.059 |
| one to go | react_ida | 1.0 | 305 | 0.582 | 0.889 | 175 | 186 | 0.485 | 0.515 | no goal | 0.047 | 0.059 |
| one to go | react_ida | 3.87 | 305 | 0.611 | 0.889 | 157 | 186 | 0.373 | 0.627 | no goal | 0.037 | 0.058 |
| one to go | react_ida | inf | 305 | 0.625 | 0.889 | 155 | 186 | 0.386 | 0.614 | no goal | 0.035 | 0.058 |
| one to go | react_ida | label | 305 | 0.624 | 0.889 | 172 | 186 | 0.452 | 0.548 | no goal | 0.051 | 0.057 |
| one to go | sqlshare | 0.0 | 207 | 0.582 | 0.894 | 120 | 123 | 0.503 | 0.497 | goal | 0.039 | 0.038 |
| one to go | sqlshare | 1.0 | 207 | 0.579 | 0.894 | 120 | 123 | 0.490 | 0.510 | no goal | 0.037 | 0.038 |
| one to go | sqlshare | 3.87 | 207 | 0.590 | 0.894 | 112 | 123 | 0.461 | 0.539 | no goal | 0.038 | 0.038 |
| one to go | sqlshare | inf | 207 | 0.582 | 0.894 | 107 | 123 | 0.435 | 0.565 | no goal | 0.029 | 0.038 |
| one to go | sqlshare | label | 207 | 0.595 | 0.894 | 113 | 123 | 0.444 | 0.556 | no goal | 0.034 | 0.039 |
| one to go | trivago | 0.0 | 305 | 0.490 | 0.889 | 172 | 198 | 0.471 | 0.529 | no goal | 0.112 | 0.125 |
| one to go | trivago | 1.0 | 305 | 0.485 | 0.889 | 171 | 198 | 0.468 | 0.532 | no goal | 0.107 | 0.125 |
| one to go | trivago | 3.87 | 305 | 0.509 | 0.889 | 156 | 198 | 0.457 | 0.543 | no goal | 0.105 | 0.125 |
| one to go | trivago | inf | 305 | 0.513 | 0.889 | 164 | 198 | 0.513 | 0.487 | goal | 0.125 | 0.125 |
| one to go | trivago | label | 305 | 0.498 | 0.889 | 166 | 198 | 0.514 | 0.486 | goal | 0.125 | 0.125 |

**Run 4 (dials)**: 29 of 40 rows have AUROC < .5 (range 0.178 to 0.782)

| arm | dials | no-goal sessions (false dest.) | FD goal_recog | FD insight_global | goal sessions (AUROC) | no-goal sessions (AUROC) | AUROC | 1 - AUROC | higher top score | median score, goal | median score, no goal | no-goal sessions that adopt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| two to go | a0.5 | 279 | 0.289 | 0.803 | 303 | 276 | 0.433 | 0.567 | no goal | 0.099 | 0.123 | 29 |
| two to go | a1.0 | 279 | 0.302 | 0.803 | 294 | 276 | 0.412 | 0.588 | no goal | 0.097 | 0.135 | 49 |
| two to go | aspiration:a0=0.9,delta=0.018 | 279 | 0.312 | 0.803 | 310 | 238 | 0.752 | 0.248 | goal | 0.134 | 0.059 | 0 |
| two to go | green:b0=15,g=0 | 279 | 0.216 | 0.803 | 310 | 279 | 0.454 | 0.546 | no goal | 0.117 | 0.128 | 0 |
| two to go | green:b0=15,g=3 | 279 | 0.292 | 0.803 | 310 | 279 | 0.361 | 0.639 | no goal | 0.129 | 0.183 | 0 |
| two to go | green:b0=5,g=3 | 279 | 0.215 | 0.803 | 310 | 279 | 0.387 | 0.613 | no goal | 0.069 | 0.092 | 0 |
| two to go | cutoff:c=0.06 | 279 | 0.292 | 0.803 | 310 | 279 | 0.566 | 0.434 | goal | 0.073 | 0.068 | 0 |
| two to go | frustration:k=9 | 279 | 0.223 | 0.803 | 310 | 279 | 0.355 | 0.645 | no goal | 0.097 | 0.143 | 0 |
| two to go | g0.1U | 279 | 0.197 | 0.803 | 308 | 276 | 0.477 | 0.523 | no goal | 0.101 | 0.106 | 0 |
| two to go | g0.25R | 279 | 0.159 | 0.803 | 308 | 276 | 0.485 | 0.515 | no goal | 0.097 | 0.108 | 0 |
| two to go | g0.25U | 279 | 0.153 | 0.803 | 308 | 276 | 0.511 | 0.489 | goal | 0.110 | 0.108 | 0 |
| two to go | g0.65U | 279 | 0.136 | 0.803 | 314 | 276 | 0.555 | 0.445 | goal | 0.127 | 0.107 | 0 |
| two to go | g1.0R | 279 | 0.147 | 0.803 | 315 | 276 | 0.511 | 0.489 | goal | 0.106 | 0.109 | 0 |
| two to go | g1.0U | 279 | 0.101 | 0.803 | 317 | 276 | 0.576 | 0.424 | goal | 0.132 | 0.104 | 0 |
| two to go | aspiration:a0=0.8,delta=0.018 | 279 | 0.314 | 0.803 | 310 | 208 | 0.782 | 0.218 | goal | 0.127 | 0.050 | 0 |
| two to go | cutoff:c=0.325 | 279 | 0.420 | 0.803 | 310 | 279 | 0.323 | 0.677 | no goal | 0.139 | 0.275 | 0 |
| two to go | frustration:k=5 | 279 | 0.228 | 0.803 | 310 | 279 | 0.420 | 0.580 | no goal | 0.067 | 0.084 | 0 |
| two to go | mvt:w=3 | 279 | 0.181 | 0.803 | 310 | 279 | 0.454 | 0.546 | no goal | 0.050 | 0.054 | 0 |
| two to go | mvt:w=10 | 279 | 0.202 | 0.803 | 310 | 279 | 0.445 | 0.555 | no goal | 0.116 | 0.124 | 0 |
| two to go | off | 279 | 0.230 | 0.803 | 308 | 276 | 0.467 | 0.533 | no goal | 0.092 | 0.103 | 0 |
| one to go | a0.5 | 278 | 0.462 | 0.802 | 226 | 265 | 0.445 | 0.555 | no goal | 0.132 | 0.147 | 142 |
| one to go | a1.0 | 276 | 0.734 | 0.801 | 189 | 252 | 0.557 | 0.443 | goal | 0.147 | 0.133 | 270 |
| one to go | aspiration:a0=1.0,delta=0.018 | 279 | 0.324 | 0.803 | 254 | 266 | 0.507 | 0.493 | goal | 0.104 | 0.101 | 0 |
| one to go | green:b0=15,g=0 | 279 | 0.277 | 0.803 | 254 | 279 | 0.302 | 0.698 | no goal | 0.088 | 0.144 | 0 |
| one to go | green:b0=15,g=3 | 279 | 0.295 | 0.803 | 254 | 279 | 0.244 | 0.756 | no goal | 0.082 | 0.175 | 0 |
| one to go | green:b0=5,g=3 | 279 | 0.262 | 0.803 | 254 | 279 | 0.278 | 0.722 | no goal | 0.044 | 0.081 | 0 |
| one to go | cutoff:c=0.02 | 279 | 0.303 | 0.803 | 177 | 202 | 0.391 | 0.609 | no goal | 0.071 | 0.125 | 0 |
| one to go | frustration:k=11 | 279 | 0.270 | 0.803 | 254 | 279 | 0.253 | 0.747 | no goal | 0.069 | 0.142 | 0 |
| one to go | g0.1U | 279 | 0.267 | 0.803 | 251 | 276 | 0.376 | 0.624 | no goal | 0.087 | 0.127 | 0 |
| one to go | g0.25R | 279 | 0.241 | 0.803 | 253 | 276 | 0.352 | 0.648 | no goal | 0.079 | 0.128 | 0 |
| one to go | g0.25U | 279 | 0.251 | 0.803 | 253 | 276 | 0.435 | 0.565 | no goal | 0.105 | 0.127 | 0 |
| one to go | g0.65U | 279 | 0.215 | 0.803 | 261 | 276 | 0.460 | 0.540 | no goal | 0.107 | 0.126 | 0 |
| one to go | g1.0R | 279 | 0.240 | 0.803 | 267 | 276 | 0.441 | 0.559 | no goal | 0.100 | 0.125 | 0 |
| one to go | g1.0U | 279 | 0.220 | 0.803 | 267 | 276 | 0.508 | 0.492 | goal | 0.137 | 0.128 | 0 |
| one to go | aspiration:a0=0.8,delta=0.018 | 279 | 0.453 | 0.803 | 254 | 57 | 0.645 | 0.355 | goal | 0.102 | 0.050 | 0 |
| one to go | cutoff:c=0.325 | 279 | 0.514 | 0.803 | 254 | 279 | 0.178 | 0.822 | no goal | 0.101 | 0.351 | 0 |
| one to go | frustration:k=5 | 279 | 0.260 | 0.803 | 254 | 279 | 0.288 | 0.712 | no goal | 0.044 | 0.081 | 0 |
| one to go | mvt:w=3 | 279 | 0.284 | 0.803 | 254 | 279 | 0.338 | 0.662 | no goal | 0.041 | 0.057 | 0 |
| one to go | mvt:w=11 | 279 | 0.274 | 0.803 | 254 | 279 | 0.302 | 0.698 | no goal | 0.082 | 0.134 | 0 |
| one to go | off | 279 | 0.277 | 0.803 | 251 | 276 | 0.319 | 0.681 | no goal | 0.067 | 0.125 | 0 |

**Run 1 (corner)**, per setting, gp_eval definitions applied to the stored points (not in the published note)

| setting | sharing | null_sessions | FD goal_recog | FD insight_global | false_dest_insight_generic | AUROC | 1 - AUROC | goal sessions (AUROC) | no-goal sessions (AUROC) | higher top score | median score, goal | median score, no goal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 beta=3.87 | shared | 40 | 0.247 | 1.000 | 0.900 | 0.501 | 0.499 | 239 | 40 | goal | 0.228 | 0.205 |
| G1 beta=3.87 | unique | 40 | 0.259 | 1.000 | 0.900 | 0.382 | 0.618 | 240 | 40 | no goal | 0.202 | 0.294 |
| G2 | shared | 40 | 0.294 | 1.000 | 0.900 | 0.420 | 0.580 | 240 | 40 | no goal | 0.277 | 0.325 |
| G2 | unique | 40 | 0.411 | 1.000 | 0.900 | 0.479 | 0.521 | 240 | 40 | no goal | 0.257 | 0.271 |

Published pooled null table (summary.md: all settings and both sharings, every prefix including observed = 0), recomputed as the code groups it (G2 null sessions dropped, because their beta is NaN): goal_recog 0.273, insight_global 1.000, insight_generic 0.900; with the G2 null sessions included: goal_recog 0.283, insight_global 1.000, insight_generic 0.900

**Run 1 selective numbers (results note section 5), recomputed**

| method | coverage | pool_prefixes | pool_sessions | selective_hit | null_prefixes | null_sessions | null_rate_prefix_share | null_rate_sessions_with_any_answer | null_rate_session_mean_of_prefix_share |
|---|---|---|---|---|---|---|---|---|---|
| goal_recog | 0.250 | 15193 | 1311 | 0.768 | 14400 | 360 | 0.206 | 0.756 | 0.206 |
| goal_recog | 0.500 | 15193 | 1311 | 0.600 | 14400 | 360 | 0.578 | 0.989 | 0.578 |
| goal_recog_matched | 0.250 | 15193 | 1311 | 0.807 | 14400 | 360 | 0.148 | 0.569 | 0.148 |
| goal_recog_matched | 0.500 | 15193 | 1311 | 0.640 | 14400 | 360 | 0.474 | 0.881 | 0.474 |
| attention_belief | 0.250 | 10380 | 1302 | 0.292 | 6620 | 359 | 0.336 | 0.886 | 0.332 |
| attention_belief | 0.500 | 10380 | 1302 | 0.282 | 6620 | 359 | 0.613 | 0.983 | 0.609 |
| insight_generic | 0.250 | 15193 | 1311 | 0.117 | 14400 | 360 | 0.300 | 0.300 | 0.300 |
| insight_generic | 0.500 | 15193 | 1311 | 0.110 | 14400 | 360 | 0.600 | 0.600 | 0.600 |
| insight_global | 0.250 | 15193 | 1311 | 0.117 | 14400 | 360 | 0.300 | 0.300 | 0.300 |
| insight_global | 0.500 | 15193 | 1311 | 0.117 | 14400 | 360 | 0.600 | 0.600 | 0.600 |


**What "null @50%" is.** `run.risk_coverage` pools the prefixes (observed >= 1, at least two steps
before arrival) of the arriving `unique` sessions over all nine settings (eight betas and G2),
sorts them by the method's top score, and takes the score of the prefix at 50% of that list as the
threshold; "hit @50%" is hit@5 over the prefixes at or above it. "Null @50%" is the share of
**prefixes** (observed >= 1) of the `unique` no-goal sessions, again over all nine settings, whose
top score clears that threshold. For `goal_recog` that is 0.578 of 14,400 prefixes from 360
sessions (0.60 and 0.58 as published). It is not a share of sessions: at that threshold 0.989 of
the 360 no-goal sessions get an answer on at least one prefix (0.756 at 25% coverage). Every no-goal
session has 40 scored prefixes, so the session mean of the prefix share equals the prefix share.

## E. Cost

Stored per prefix and method in every run: `seconds` (wall-clock of the method call), `queries`,
`n_cands` (candidates returned, at most 5) and `timeout`; runs 2-4 add `ll_evals` and, for
`goal_recog`, `pool_size` (the candidate pool it ranked). Run 1 stores no pool size. The times were
taken inside the sweep's worker processes (63 workers in run 1, 48 in runs 2-3, 4 cells x 12 workers
in run 4), so they are wall-clock under that load. **Offline mining time is not recorded anywhere**
(no log line, no manifest field): the miners run once per database before the sweep and are cached,
so the miners' per-prefix seconds are the cost of returning the cached list, and `goal_recog`'s
seconds leave out the mining of the generic-insight list it takes candidates from. Per-cell sweep
wall-clock is in the cells' `.log` files and the run logs. Nothing was timed for this table.
CSV: `E_cost.csv` (all methods).

| run | method | prefixes | seconds_mean | seconds_median | seconds_p95 | seconds_max | timeouts | queries_mean | candidates_returned_mean | pool_size_mean | pool_size_p95 | pool_size_max | ll_evals_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 corner (all settings, both sharings) | goal_recog | 134673 | 0.1030 | 0.0229 | 0.5320 | 10.32 | 0 | 0.43 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | goal_recog_matched | 134673 | 0.0254 | 0.0217 | 0.0631 | 3.84 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | insight_global | 134673 | 0.0001 | 0.0000 | 0.0001 | 0.02 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | insight_generic | 134673 | 0.0001 | 0.0000 | 0.0001 | 0.34 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | attention_belief | 134673 | 0.0013 | 0.0014 | 0.0023 | 0.08 | 0 | 0.00 | 2.84 |  |  |  |  |
| 1 corner (all settings, both sharings) | insight_context | 134673 | 0.0396 | 0.0024 | 0.2008 | 2.61 | 0 | 0.46 | 2.84 |  |  |  |  |
| 1 corner (all settings, both sharings) | predicate_relax | 134673 | 0.0015 | 0.0017 | 0.0027 | 0.17 | 0 | 0.00 | 3.56 |  |  |  |  |
| 1 corner (all settings, both sharings) | current | 134673 | 0.0000 | 0.0000 | 0.0000 | 0.01 | 0 | 0.00 | 0.82 |  |  |  |  |
| 1 corner (all settings, both sharings) | random | 134673 | 0.0002 | 0.0002 | 0.0002 | 0.02 | 0 | 0.00 | 4.98 |  |  |  |  |
| 1 corner (all settings, both sharings) | subgroup_beam | 134673 | 0.0000 | 0.0000 | 0.0001 | 0.29 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | aide_tree | 134673 | 0.1163 | 0.0974 | 0.3063 | 1.91 | 0 | 0.97 | 3.90 |  |  |  |  |
| 1 corner (all settings, both sharings) | dsm_box | 134673 | 0.0527 | 0.0467 | 0.1172 | 1.23 | 0 | 0.00 | 2.21 |  |  |  |  |
| 1 corner (all settings, both sharings) | markov | 134673 | 0.0243 | 0.0207 | 0.0298 | 10.95 | 0 | 0.00 | 4.88 |  |  |  |  |
| 1 corner (all settings, both sharings) | gru | 134673 | 0.0375 | 0.0339 | 0.0635 | 0.40 | 0 | 0.00 | 4.75 |  |  |  |  |
| 1 corner (all settings, both sharings) | transformer | 134673 | 0.0288 | 0.0267 | 0.0397 | 0.38 | 0 | 0.00 | 4.76 |  |  |  |  |
| 1 corner (all settings, both sharings) | crowd | 134673 | 0.0004 | 0.0004 | 0.0006 | 0.05 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | implicit_labels | 134673 | 0.0647 | 0.0613 | 0.1572 | 1.59 | 0 | 1.86 | 0.87 |  |  |  |  |
| 2 profiles (all cells) | goal_recog | 225837 | 0.1537 | 0.0317 | 0.7032 | 8.99 | 0 | 0.93 | 5.00 | 193 | 270 | 313 | 154 |
| 2 profiles (all cells) | insight_global | 225837 | 0.0001 | 0.0000 | 0.0005 | 0.25 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 2 profiles (all cells) | insight_generic | 225837 | 0.0000 | 0.0000 | 0.0001 | 0.07 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 2 profiles (all cells) | attention_belief | 225837 | 0.0016 | 0.0016 | 0.0023 | 0.18 | 0 | 0.00 | 2.35 |  |  |  | 0 |
| 2 profiles (all cells) | predicate_relax | 225837 | 0.0019 | 0.0019 | 0.0029 | 0.28 | 0 | 0.00 | 1.93 |  |  |  | 0 |
| 2 profiles (all cells) | current | 225837 | 0.0000 | 0.0000 | 0.0000 | 0.03 | 0 | 0.00 | 0.54 |  |  |  | 0 |
| 2 profiles (all cells) | random | 225837 | 0.0002 | 0.0001 | 0.0002 | 0.03 | 0 | 0.00 | 4.99 |  |  |  | 0 |
| 3 beta (all cells) | goal_recog | 382642 | 0.1450 | 0.0285 | 0.6516 | 13.24 | 0 | 0.92 | 5.00 | 194 | 273 | 310 | 159 |
| 3 beta (all cells) | insight_global | 382642 | 0.0001 | 0.0000 | 0.0004 | 0.06 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 3 beta (all cells) | insight_generic | 382642 | 0.0000 | 0.0000 | 0.0001 | 0.06 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 3 beta (all cells) | attention_belief | 382642 | 0.0014 | 0.0014 | 0.0023 | 0.33 | 0 | 0.00 | 2.28 |  |  |  | 0 |
| 3 beta (all cells) | predicate_relax | 382642 | 0.0018 | 0.0018 | 0.0028 | 0.36 | 0 | 0.00 | 1.87 |  |  |  | 0 |
| 3 beta (all cells) | current | 382642 | 0.0000 | 0.0000 | 0.0000 | 0.01 | 0 | 0.00 | 0.53 |  |  |  | 0 |
| 3 beta (all cells) | random | 382642 | 0.0002 | 0.0001 | 0.0002 | 0.11 | 0 | 0.00 | 4.98 |  |  |  | 0 |
| 4 dials (all cells) | goal_recog | 302158 | 0.2404 | 0.0390 | 1.2039 | 22.53 | 0 | 1.04 | 5.00 | 199 | 275 | 322 | 176 |
| 4 dials (all cells) | insight_global | 302158 | 0.0001 | 0.0000 | 0.0000 | 0.68 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 4 dials (all cells) | insight_generic | 302158 | 0.0001 | 0.0000 | 0.0001 | 0.61 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 4 dials (all cells) | attention_belief | 302158 | 0.0024 | 0.0015 | 0.0075 | 1.00 | 0 | 0.00 | 3.38 |  |  |  | 0 |
| 4 dials (all cells) | predicate_relax | 302158 | 0.0052 | 0.0018 | 0.0084 | 4.44 | 0 | 0.00 | 2.82 |  |  |  | 0 |
| 4 dials (all cells) | current | 302158 | 0.0000 | 0.0000 | 0.0000 | 0.03 | 0 | 0.00 | 0.74 |  |  |  | 0 |
| 4 dials (all cells) | random | 302158 | 0.0002 | 0.0001 | 0.0002 | 0.43 | 0 | 0.00 | 5.00 |  |  |  | 0 |


## Not computable from the stored files

- A published session-bootstrap interval for run 1's H1 (the registered test is a Wilcoxon test); the
  interval shown is computed here with the same bootstrap as the later runs.
- `goal_recog`'s candidate-pool size and likelihood evaluations in run 1 (not stored).
- Offline mining time in any run (not stored).
- The goal under which each individual step was generated (the scored-session files keep per-prefix
  records only). Section C rebuilds it from the per-prefix active goal and checks it against
  `n_switches`.

## Other things seen while recomputing

- `summary.md` of run 1, "Null sessions" table: the code groups by (seed, family, beta, sharing,
  session); beta is NaN for G2 and pandas drops NaN keys, so G2's no-goal sessions are left out
  (`goal_recog` 0.273 as published, 0.283 with them).
- `elicitation.csv` of run 1 (post-hoc elicitation without anchoring) groups the same way: its
  `sessions` column is 1,087, the G1 sessions only, of 1,317 arriving `unique` sessions.
