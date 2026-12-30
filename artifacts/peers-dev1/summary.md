# Peers ablation, dev run (seeds 0-9)

**Question.** In the profile experiment (GP v2, `search-paper` `tpcds-gp-prereg.md`) `goal_recog` receives the endpoints of the other 59 sessions on the database among its candidates. What do those endpoints add to its hit rate?

**Method.** `goal_recog_nopeers` (`recognition.py`, commit `2bbb9ed`) is `goal_recog` with those endpoints left out of the candidates. Nothing else changes: the refinements of the last five visited states, the plain miner's top 100, the uniform prior, beta 3.87, the ranking. On a session with no peers the two return the same list (`tests/test_peers.py`). On the same sessions, (goal_recog - ref) - (goal_recog_nopeers - ref) = goal_recog - goal_recog_nopeers, so that one paired difference is what the endpoints add to every lead.

**Run.** `run_all.sh`: the profile experiment's grid as its held-out run had it (5 profiles x 2 arms x 3 goal shares, 60 sessions per database, 600 per cell, 18,000 sessions; `run_cell.sh`), five methods (`env.sh`). 72 minutes at two streams of 24 workers (the launcher test ran beside it for 16 of them). No failure, no method timeout.

**Checks.**
- 73 tests pass at `2bbb9ed` with `PYTHONHASHSEED=0` (the 70 of `dials` and three new ones).
- Regression: one cell (ESW, two to go, share 0.75, seed 0) run from the `dials` source at `7a1f570` and from this branch gives identical points for `goal_recog`, `crowd`, `insight_global` and `attention_belief` in every column but the two timing columns, the likelihood-evaluation count included.
- The pooled hit rates and differences of four cells were recomputed from the points without `gp_eval` and agree with `analysis/`.
- `run_heldout.sh` was tested with `TEST=1` (dev seeds 0 and 1, 12 sessions per database, a scratch output directory): all three stages ran, 30 cells, 16 minutes at two streams of 6 workers beside the dev run. Its guards refused a missing pre-registration, one without a `**Frozen` line, a `**Frozen` line naming no commit, a commit that is not an ancestor of HEAD, and uncommitted run scripts. It was not run on seeds 240-249, and no database for those seeds exists.

## What dev shows

- **The endpoints lower `goal_recog`'s hit@5 in all ten profile x arm cells**, with the 95% interval below 0 in nine (REACT-IDA at two to go: -0.007 [-0.017, +0.003]). The size is -0.007 to -0.049 in nine cells and -0.142 under REACT-IDA at one to go.
- **Every lead is larger without them.** ESW two to go +0.149 against +0.140; ESW one to go +0.222 against +0.177; RDA one to go +0.146 against +0.120.
- **Why.** A session's goal is also another session's in 61-64% of scored sessions, but that other session arrived in only 0.3-10.4% (arrival is rare under the fitted profiles). Where it did, the endpoints help at two to go (ESW: +0.090 on 48 sessions). Everywhere else they are 11-54 extra candidates that are not the goal (ESW: -0.014 on 905 sessions). The hit rate falls even at goal share 0.25, where almost no goal is shared.
- **`crowd`**, the endpoints ranked by how many sessions ended there, scores 0.002-0.031.
- **Sessions without a goal, two to go: the endpoints lower the false-destination rate**, by 0.05 (ESW, RDA), 0.29 (trivago, REACT-IDA) and 0.46 (SQLShare). When no observed action tells the candidates apart the posterior is flat and the top five follows the pool's order, in which the endpoints precede the miner's list; the endpoints are mostly not plants and the miner's top insights are. Under SQLShare at share 0.5 the posterior is flat at 35% of those prefixes: the false-destination rate there is 0.23 with the endpoints and 0.94 without. At one to go the two rates are equal within 0.02.
- **Without the endpoints `goal_recog` still names fewer false destinations than mining with roles** at two to go: by 0.28 (SQLShare) to 0.82 (RDA).
- **Separation** (AUROC of the top score between sessions with and without a goal) moves by at most 0.03 either way.

## The drafted rules applied to dev

| # | Rule | Result | Verdict |
|---|---|---|---|
| P1 | `goal_recog_nopeers` - `insight_global` >= +0.12, lower bound > 0 (ESW, two to go: the lead over mining with roles holds without the endpoints (H1a's threshold)) | 0.234 vs 0.085, +0.149 [+0.125, +0.173], seed-level [+0.111, +0.181], n = 953, seeds +/-: 10/0 | **pass** |
| P2 | `goal_recog_nopeers` - `attention_belief` >= +0.15, lower bound > 0 (ESW, one to go: the lead over the local heuristic holds without the endpoints (H2a's threshold)) | 0.391 vs 0.169, +0.222 [+0.202, +0.243], seed-level [+0.200, +0.242], n = 924, seeds +/-: 10/0 | **pass** |
| P3 | `goal_recog_nopeers` - `attention_belief` >= +0.10, lower bound > 0 (RDA, one to go: the lead over the local heuristic holds without the endpoints (H2b's threshold)) | 0.505 vs 0.358, +0.146 [+0.117, +0.175], seed-level [+0.101, +0.195], n = 512, seeds +/-: 10/0 | **pass** |
| P4 | `goal_recog` - `goal_recog_nopeers`: upper bound < +0.02 (in the three cells of P1-P3 the endpoints add less than 0.02 to hit@5) | esw shallow-2: 0.225 vs 0.234, -0.008 [-0.014, -0.003], seed-level [-0.014, -0.002], n = 953, seeds +/-: 2/8<br>esw shallow-1: 0.346 vs 0.391, -0.045 [-0.053, -0.037], seed-level [-0.052, -0.037], n = 924, seeds +/-: 0/10<br>rda shallow-1: 0.478 vs 0.505, -0.026 [-0.041, -0.013], seed-level [-0.042, -0.011], n = 512, seeds +/-: 0/8 | **pass** |
| P5 | `goal_recog` - `goal_recog_nopeers` <= -0.02, upper bound < 0 (ESW, one to go: the endpoints lower hit@5) | 0.346 vs 0.391, -0.045 [-0.053, -0.037], seed-level [-0.052, -0.037], n = 924, seeds +/-: 0/10 | **pass** |
| P6 | the 95% interval of `goal_recog` - `goal_recog_nopeers` (hit@5) lies below 0 in at least 7 of the ten profile x arm cells (the endpoints lower hit@5 across profiles) | below 0 in 9 of 10; above 0 in 0:  | **pass** |
| P7 | `goal_recog` - `goal_recog_nopeers` <= -0.02, upper bound < 0 (two to go, sessions without a goal: the endpoints lower the false-destination rate, in each profile) | esw shallow-2: 0.124 vs 0.175, -0.050 [-0.062, -0.039], seed-level [-0.066, -0.034], n = 847, seeds +/-: 1/9<br>sqlshare shallow-2: 0.176 vs 0.633, -0.457 [-0.493, -0.420], seed-level [-0.563, -0.329], n = 556, seeds +/-: 0/10<br>rda shallow-2: 0.042 vs 0.090, -0.048 [-0.062, -0.035], seed-level [-0.062, -0.030], n = 846, seeds +/-: 1/9<br>trivago shallow-2: 0.061 vs 0.354, -0.293 [-0.320, -0.266], seed-level [-0.346, -0.222], n = 839, seeds +/-: 0/10<br>react_ida shallow-2: 0.262 vs 0.553, -0.290 [-0.319, -0.263], seed-level [-0.349, -0.231], n = 845, seeds +/-: 0/10 | **pass** |
| P8 | `goal_recog_nopeers` - `insight_global` <= -0.20, upper bound < 0 (two to go, sessions without a goal: without the endpoints goal recognition still names fewer false destinations than mining with roles, in each profile (H4's threshold)) | esw shallow-2: 0.175 vs 0.910, -0.736 [-0.758, -0.712], seed-level [-0.839, -0.544], n = 847, seeds +/-: 1/9<br>sqlshare shallow-2: 0.633 vs 0.912, -0.279 [-0.315, -0.244], seed-level [-0.344, -0.187], n = 556, seeds +/-: 1/9<br>rda shallow-2: 0.090 vs 0.910, -0.820 [-0.845, -0.794], seed-level [-0.918, -0.632], n = 846, seeds +/-: 1/9<br>trivago shallow-2: 0.354 vs 0.909, -0.556 [-0.587, -0.525], seed-level [-0.644, -0.405], n = 839, seeds +/-: 1/9<br>react_ida shallow-2: 0.553 vs 0.911, -0.358 [-0.391, -0.325], seed-level [-0.481, -0.163], n = 845, seeds +/-: 1/9 | **pass** |

`goal_recog`'s own leads on the same sessions (no verdict; the threshold is the profile experiment's):

| Profile | Arm | Against | Threshold | goal_recog | goal_recog_nopeers |
|---|---|---|---|---|---|
| esw | shallow-2 | insight_global | +0.12 | +0.140 [+0.115, +0.166], n = 953 | +0.149 [+0.125, +0.173], n = 953 |
| esw | shallow-1 | attention_belief | +0.15 | +0.177 [+0.158, +0.199], n = 924 | +0.222 [+0.202, +0.243], n = 924 |
| rda | shallow-1 | attention_belief | +0.10 | +0.120 [+0.093, +0.148], n = 512 | +0.146 [+0.117, +0.175], n = 512 |
| trivago | shallow-1 | attention_belief | +0.13 | +0.145 [+0.117, +0.173], n = 571 | +0.159 [+0.131, +0.188], n = 571 |
| sqlshare | shallow-2 | insight_global | +0.04 | +0.039 [+0.005, +0.070], n = 402 | +0.063 [+0.033, +0.093], n = 402 |
| sqlshare | shallow-1 | attention_belief | +0.03 | +0.043 [+0.013, +0.073], n = 381 | +0.093 [+0.061, +0.126], n = 381 |


## Tables

## Peers ablation: goal recognition with and without other sessions' endpoints

hit@5 on sessions with a goal (scored against the assigned goal), goal shares pooled unless a share is given. Intervals are 95% session bootstraps; seed-level intervals and seed counts are in pairs.csv.

### hit@5, shares pooled

| Profile | Arm | n | goal_recog | no peers | crowd | insight_global | attention_belief | goal_recog − no peers [95% CI] | seeds +/− |
|---|---|---|---|---|---|---|---|---|---|
| esw | shallow-2 | 953 | 0.225 | 0.234 | 0.005 | 0.085 | 0.069 | -0.008 [-0.014, -0.003] | 2/8 |
| esw | shallow-1 | 924 | 0.346 | 0.391 | 0.015 | 0.084 | 0.169 | -0.045 [-0.053, -0.037] | 0/10 |
| sqlshare | shallow-2 | 402 | 0.091 | 0.115 | 0.005 | 0.052 | 0.060 | -0.024 [-0.040, -0.011] | 0/7 |
| sqlshare | shallow-1 | 381 | 0.519 | 0.568 | 0.010 | 0.055 | 0.476 | -0.049 [-0.071, -0.029] | 0/10 |
| rda | shallow-2 | 585 | 0.062 | 0.079 | 0.003 | 0.087 | 0.047 | -0.016 [-0.029, -0.004] | 0/6 |
| rda | shallow-1 | 512 | 0.478 | 0.505 | 0.002 | 0.104 | 0.358 | -0.026 [-0.041, -0.013] | 0/8 |
| trivago | shallow-2 | 611 | 0.059 | 0.078 | 0.003 | 0.093 | 0.047 | -0.018 [-0.029, -0.009] | 1/8 |
| trivago | shallow-1 | 571 | 0.494 | 0.508 | 0.011 | 0.100 | 0.349 | -0.014 [-0.023, -0.006] | 1/9 |
| react_ida | shallow-2 | 653 | 0.087 | 0.094 | 0.009 | 0.080 | 0.056 | -0.007 [-0.017, +0.003] | 2/5 |
| react_ida | shallow-1 | 550 | 0.479 | 0.621 | 0.031 | 0.089 | 0.860 | -0.142 [-0.168, -0.115] | 0/10 |

### The profile experiment's leads, with and without the endpoints (shares pooled)

| Profile | Arm | Against | Lead of goal_recog [95% CI] | Lead of no peers [95% CI] |
|---|---|---|---|---|
| esw | shallow-2 | insight_global | +0.140 [+0.115, +0.166] | +0.149 [+0.125, +0.173] |
| esw | shallow-1 | attention_belief | +0.177 [+0.158, +0.199] | +0.222 [+0.202, +0.243] |
| sqlshare | shallow-2 | insight_global | +0.039 [+0.005, +0.070] | +0.063 [+0.033, +0.093] |
| sqlshare | shallow-1 | attention_belief | +0.043 [+0.013, +0.073] | +0.093 [+0.061, +0.126] |
| rda | shallow-2 | insight_global | -0.025 [-0.054, +0.003] | -0.009 [-0.036, +0.017] |
| rda | shallow-1 | attention_belief | +0.120 [+0.093, +0.148] | +0.146 [+0.117, +0.175] |
| trivago | shallow-2 | insight_global | -0.034 [-0.064, -0.004] | -0.016 [-0.042, +0.012] |
| trivago | shallow-1 | attention_belief | +0.145 [+0.117, +0.173] | +0.159 [+0.131, +0.188] |
| react_ida | shallow-2 | insight_global | +0.007 [-0.022, +0.036] | +0.015 [-0.012, +0.041] |
| react_ida | shallow-1 | attention_belief | -0.381 [-0.422, -0.340] | -0.238 [-0.274, -0.203] |

### Per goal share: goal_recog − no peers

| Profile | Arm | 0.25 | 0.5 | 0.75 |
|---|---|---|---|---|
| esw | shallow-2 | -0.012 [-0.021, -0.003] | -0.008 [-0.015, -0.000] | -0.008 [-0.017, +0.002] |
| esw | shallow-1 | -0.048 [-0.069, -0.029] | -0.047 [-0.061, -0.033] | -0.042 [-0.053, -0.031] |
| sqlshare | shallow-2 | -0.009 [-0.027, +0.000] | -0.031 [-0.061, -0.007] | -0.025 [-0.048, -0.006] |
| sqlshare | shallow-1 | -0.008 [-0.033, +0.021] | -0.056 [-0.095, -0.020] | -0.061 [-0.093, -0.032] |
| rda | shallow-2 | -0.009 [-0.035, +0.017] | +0.000 [-0.016, +0.016] | -0.030 [-0.054, -0.009] |
| rda | shallow-1 | -0.044 [-0.088, -0.010] | -0.032 [-0.060, -0.008] | -0.016 [-0.033, -0.002] |
| trivago | shallow-2 | -0.007 [-0.031, +0.015] | -0.016 [-0.033, -0.002] | -0.024 [-0.041, -0.009] |
| trivago | shallow-1 | -0.014 [-0.035, +0.002] | -0.011 [-0.027, +0.002] | -0.016 [-0.029, -0.002] |
| react_ida | shallow-2 | -0.014 [-0.036, -0.001] | -0.018 [-0.039, +0.001] | +0.002 [-0.013, +0.020] |
| react_ida | shallow-1 | -0.137 [-0.195, -0.080] | -0.157 [-0.209, -0.106] | -0.135 [-0.171, -0.099] |

### Goals shared between sessions, and the pool

`shared`: share of scored sessions whose goal another session on the database also pursues; `arrived peer`: ... and that session arrived; `peer match`: at some scored prefix only the endpoints put a match for the goal in the pool. The last columns split goal_recog − no peers by whether an arrived same-goal peer exists.

| Profile | Arm | Share | scored | shared | arrived peer | peer match | pool recall (with / without) | pool size (with / without) | diff, arrived peer (n) | diff, none (n) |
|---|---|---|---|---|---|---|---|---|---|---|
| esw | shallow-2 | pooled | 953 | 0.622 | 0.050 | 0.057 | 0.479 / 0.440 | 190 / 160 | +0.090 (48) | -0.014 (905) |
| esw | shallow-2 | 0.25 | 175 | 0.034 | 0.000 | 0.006 | 0.445 / 0.442 | 194 / 163 |  (0) | -0.012 (175) |
| esw | shallow-2 | 0.5 | 313 | 0.466 | 0.035 | 0.042 | 0.472 / 0.449 | 189 / 159 | +0.046 (11) | -0.010 (302) |
| esw | shallow-2 | 0.75 | 465 | 0.948 | 0.080 | 0.086 | 0.496 / 0.432 | 189 / 159 | +0.103 (37) | -0.017 (428) |
| esw | shallow-1 | pooled | 924 | 0.624 | 0.089 | 0.039 | 0.914 / 0.903 | 203 / 173 | -0.006 (82) | -0.049 (842) |
| esw | shallow-1 | 0.25 | 168 | 0.036 | 0.006 | 0.006 | 0.905 / 0.902 | 206 / 177 | +0.500 (1) | -0.052 (167) |
| esw | shallow-1 | 0.5 | 304 | 0.464 | 0.062 | 0.023 | 0.911 / 0.906 | 202 / 171 | -0.025 (19) | -0.049 (285) |
| esw | shallow-1 | 0.75 | 452 | 0.951 | 0.137 | 0.062 | 0.920 / 0.901 | 203 / 172 | -0.008 (62) | -0.047 (390) |
| sqlshare | shallow-2 | pooled | 402 | 0.612 | 0.005 | 0.005 | 0.266 / 0.262 | 129 / 118 | +0.000 (2) | -0.024 (400) |
| sqlshare | shallow-2 | 0.25 | 75 | 0.040 | 0.000 | 0.000 | 0.323 / 0.323 | 140 / 127 |  (0) | -0.009 (75) |
| sqlshare | shallow-2 | 0.5 | 131 | 0.443 | 0.008 | 0.008 | 0.247 / 0.239 | 127 / 117 | +0.000 (1) | -0.031 (130) |
| sqlshare | shallow-2 | 0.75 | 196 | 0.944 | 0.005 | 0.005 | 0.256 / 0.254 | 126 / 115 | +0.000 (1) | -0.025 (195) |
| sqlshare | shallow-1 | pooled | 381 | 0.612 | 0.034 | 0.008 | 0.977 / 0.973 | 178 / 144 | -0.011 (13) | -0.051 (368) |
| sqlshare | shallow-1 | 0.25 | 70 | 0.043 | 0.000 | 0.043 | 0.965 / 0.947 | 183 / 150 |  (0) | -0.008 (70) |
| sqlshare | shallow-1 | 0.5 | 125 | 0.440 | 0.024 | 0.000 | 0.980 / 0.980 | 175 / 142 | -0.048 (3) | -0.056 (122) |
| sqlshare | shallow-1 | 0.75 | 186 | 0.941 | 0.054 | 0.000 | 0.979 / 0.979 | 177 / 144 | +0.000 (10) | -0.064 (176) |
| rda | shallow-2 | pooled | 585 | 0.609 | 0.012 | 0.019 | 0.272 / 0.256 | 162 / 117 | +0.143 (7) | -0.018 (578) |
| rda | shallow-2 | 0.25 | 115 | 0.043 | 0.009 | 0.017 | 0.276 / 0.259 | 163 / 116 | +0.000 (1) | -0.009 (114) |
| rda | shallow-2 | 0.5 | 191 | 0.482 | 0.016 | 0.021 | 0.239 / 0.224 | 164 / 118 | +0.333 (3) | -0.005 (188) |
| rda | shallow-2 | 0.75 | 279 | 0.928 | 0.011 | 0.018 | 0.292 / 0.277 | 161 / 118 | +0.000 (3) | -0.031 (276) |
| rda | shallow-1 | pooled | 512 | 0.611 | 0.059 | 0.004 | 0.974 / 0.972 | 191 / 137 | +0.026 (30) | -0.030 (482) |
| rda | shallow-1 | 0.25 | 99 | 0.040 | 0.010 | 0.000 | 0.975 / 0.975 | 191 / 137 | +0.000 (1) | -0.044 (98) |
| rda | shallow-1 | 0.5 | 167 | 0.467 | 0.030 | 0.000 | 0.975 / 0.975 | 192 / 138 | +0.033 (5) | -0.034 (162) |
| rda | shallow-1 | 0.75 | 246 | 0.939 | 0.098 | 0.008 | 0.974 / 0.969 | 190 / 137 | +0.025 (24) | -0.020 (222) |
| trivago | shallow-2 | pooled | 611 | 0.632 | 0.003 | 0.010 | 0.269 / 0.263 | 160 / 122 | +0.000 (2) | -0.019 (609) |
| trivago | shallow-2 | 0.25 | 108 | 0.046 | 0.000 | 0.019 | 0.244 / 0.236 | 161 / 121 |  (0) | -0.007 (108) |
| trivago | shallow-2 | 0.5 | 196 | 0.449 | 0.000 | 0.010 | 0.272 / 0.266 | 160 / 122 |  (0) | -0.016 (196) |
| trivago | shallow-2 | 0.75 | 307 | 0.954 | 0.007 | 0.007 | 0.277 / 0.271 | 159 / 122 | +0.000 (2) | -0.024 (305) |
| trivago | shallow-1 | pooled | 571 | 0.644 | 0.046 | 0.018 | 0.926 / 0.919 | 186 / 133 | -0.043 (26) | -0.013 (545) |
| trivago | shallow-1 | 0.25 | 96 | 0.052 | 0.000 | 0.010 | 0.913 / 0.911 | 186 / 132 |  (0) | -0.014 (96) |
| trivago | shallow-1 | 0.5 | 181 | 0.459 | 0.039 | 0.011 | 0.925 / 0.922 | 185 / 132 | -0.048 (7) | -0.009 (174) |
| trivago | shallow-1 | 0.75 | 294 | 0.952 | 0.065 | 0.024 | 0.930 / 0.920 | 187 / 133 | -0.041 (19) | -0.015 (275) |
| react_ida | shallow-2 | pooled | 653 | 0.622 | 0.011 | 0.018 | 0.271 / 0.253 | 131 / 110 | +0.036 (7) | -0.008 (646) |
| react_ida | shallow-2 | 0.25 | 122 | 0.041 | 0.000 | 0.008 | 0.258 / 0.250 | 131 / 111 |  (0) | -0.014 (122) |
| react_ida | shallow-2 | 0.5 | 212 | 0.476 | 0.014 | 0.005 | 0.264 / 0.260 | 133 / 111 | +0.083 (3) | -0.019 (209) |
| react_ida | shallow-2 | 0.75 | 319 | 0.940 | 0.013 | 0.031 | 0.281 / 0.250 | 130 / 109 | +0.000 (4) | +0.002 (315) |
| react_ida | shallow-1 | pooled | 550 | 0.627 | 0.104 | 0.000 | 1.000 / 1.000 | 173 / 131 | -0.189 (57) | -0.137 (493) |
| react_ida | shallow-1 | 0.25 | 104 | 0.038 | 0.010 | 0.000 | 1.000 / 1.000 | 171 / 131 | +0.000 (1) | -0.138 (103) |
| react_ida | shallow-1 | 0.5 | 173 | 0.480 | 0.081 | 0.000 | 1.000 / 1.000 | 173 / 131 | -0.203 (14) | -0.153 (159) |
| react_ida | shallow-1 | 0.75 | 273 | 0.945 | 0.154 | 0.000 | 1.000 / 1.000 | 173 / 132 | -0.189 (42) | -0.125 (231) |

### Sessions without a goal: false-destination rate and separation

| Profile | Arm | Share | n | goal_recog | no peers | insight_global | goal_recog − no peers [95% CI] | AUROC (with / without) |
|---|---|---|---|---|---|---|---|---|
| esw | shallow-2 | pooled | 847 | 0.124 | 0.175 | 0.910 | -0.050 [-0.062, -0.039] | 0.544 / 0.552 |
| esw | shallow-2 | 0.25 | 425 | 0.091 | 0.169 | 0.922 | -0.078 [-0.095, -0.063] | 0.559 / 0.575 |
| esw | shallow-2 | 0.5 | 287 | 0.148 | 0.181 | 0.902 | -0.033 [-0.052, -0.014] | 0.526 / 0.540 |
| esw | shallow-2 | 0.75 | 135 | 0.180 | 0.180 | 0.889 | +0.000 [-0.034, +0.034] | 0.566 / 0.557 |
| esw | shallow-1 | pooled | 847 | 0.209 | 0.206 | 0.910 | +0.003 [-0.007, +0.013] | 0.521 / 0.518 |
| esw | shallow-1 | 0.25 | 425 | 0.191 | 0.212 | 0.922 | -0.022 [-0.033, -0.010] | 0.532 / 0.537 |
| esw | shallow-1 | 0.5 | 287 | 0.224 | 0.202 | 0.902 | +0.022 [+0.005, +0.041] | 0.520 / 0.519 |
| esw | shallow-1 | 0.75 | 135 | 0.233 | 0.195 | 0.889 | +0.038 [+0.011, +0.068] | 0.512 / 0.509 |
| sqlshare | shallow-2 | pooled | 556 | 0.176 | 0.633 | 0.912 | -0.457 [-0.493, -0.420] | 0.555 / 0.533 |
| sqlshare | shallow-2 | 0.25 | 281 | 0.128 | 0.639 | 0.929 | -0.511 [-0.562, -0.459] | 0.595 / 0.598 |
| sqlshare | shallow-2 | 0.5 | 187 | 0.188 | 0.621 | 0.904 | -0.433 [-0.495, -0.370] | 0.519 / 0.525 |
| sqlshare | shallow-2 | 0.75 | 88 | 0.304 | 0.637 | 0.875 | -0.333 [-0.424, -0.244] | 0.584 / 0.536 |
| sqlshare | shallow-1 | pooled | 556 | 0.610 | 0.627 | 0.912 | -0.017 [-0.033, -0.003] | 0.490 / 0.497 |
| sqlshare | shallow-1 | 0.25 | 281 | 0.618 | 0.633 | 0.929 | -0.014 [-0.037, +0.008] | 0.577 / 0.584 |
| sqlshare | shallow-1 | 0.5 | 187 | 0.600 | 0.619 | 0.904 | -0.019 [-0.042, +0.002] | 0.447 / 0.450 |
| sqlshare | shallow-1 | 0.75 | 88 | 0.602 | 0.627 | 0.875 | -0.025 [-0.061, +0.005] | 0.505 / 0.503 |
| rda | shallow-2 | pooled | 846 | 0.042 | 0.090 | 0.910 | -0.048 [-0.062, -0.035] | 0.283 / 0.253 |
| rda | shallow-2 | 0.25 | 424 | 0.048 | 0.099 | 0.922 | -0.052 [-0.072, -0.034] | 0.236 / 0.216 |
| rda | shallow-2 | 0.5 | 287 | 0.033 | 0.081 | 0.902 | -0.048 [-0.070, -0.028] | 0.316 / 0.286 |
| rda | shallow-2 | 0.75 | 135 | 0.043 | 0.082 | 0.889 | -0.038 [-0.073, -0.009] | 0.289 / 0.264 |
| rda | shallow-1 | pooled | 846 | 0.178 | 0.181 | 0.910 | -0.003 [-0.009, +0.002] | 0.395 / 0.404 |
| rda | shallow-1 | 0.25 | 424 | 0.195 | 0.200 | 0.922 | -0.005 [-0.012, +0.000] | 0.421 / 0.415 |
| rda | shallow-1 | 0.5 | 287 | 0.160 | 0.167 | 0.902 | -0.007 [-0.021, +0.004] | 0.373 / 0.400 |
| rda | shallow-1 | 0.75 | 135 | 0.164 | 0.153 | 0.889 | +0.011 [-0.001, +0.024] | 0.382 / 0.399 |
| trivago | shallow-2 | pooled | 839 | 0.061 | 0.354 | 0.909 | -0.293 [-0.320, -0.266] | 0.507 / 0.502 |
| trivago | shallow-2 | 0.25 | 422 | 0.072 | 0.350 | 0.922 | -0.277 [-0.317, -0.238] | 0.494 / 0.481 |
| trivago | shallow-2 | 0.5 | 284 | 0.045 | 0.341 | 0.901 | -0.297 [-0.345, -0.251] | 0.499 / 0.494 |
| trivago | shallow-2 | 0.75 | 133 | 0.059 | 0.393 | 0.887 | -0.334 [-0.399, -0.267] | 0.533 / 0.535 |
| trivago | shallow-1 | pooled | 839 | 0.491 | 0.481 | 0.909 | +0.009 [-0.003, +0.020] | 0.484 / 0.502 |
| trivago | shallow-1 | 0.25 | 422 | 0.502 | 0.497 | 0.922 | +0.005 [-0.010, +0.021] | 0.528 / 0.526 |
| trivago | shallow-1 | 0.5 | 284 | 0.468 | 0.448 | 0.901 | +0.020 [+0.002, +0.038] | 0.439 / 0.480 |
| trivago | shallow-1 | 0.75 | 133 | 0.502 | 0.504 | 0.887 | -0.002 [-0.034, +0.028] | 0.536 / 0.526 |
| react_ida | shallow-2 | pooled | 845 | 0.262 | 0.553 | 0.911 | -0.290 [-0.319, -0.263] | 0.474 / 0.485 |
| react_ida | shallow-2 | 0.25 | 424 | 0.210 | 0.546 | 0.925 | -0.336 [-0.376, -0.295] | 0.470 / 0.493 |
| react_ida | shallow-2 | 0.5 | 286 | 0.308 | 0.546 | 0.902 | -0.238 [-0.285, -0.191] | 0.495 / 0.495 |
| react_ida | shallow-2 | 0.75 | 135 | 0.330 | 0.588 | 0.889 | -0.258 [-0.332, -0.183] | 0.495 / 0.486 |
| react_ida | shallow-1 | pooled | 845 | 0.621 | 0.622 | 0.911 | -0.002 [-0.015, +0.012] | 0.439 / 0.432 |
| react_ida | shallow-1 | 0.25 | 424 | 0.620 | 0.618 | 0.925 | +0.002 [-0.018, +0.024] | 0.453 / 0.428 |
| react_ida | shallow-1 | 0.5 | 286 | 0.616 | 0.610 | 0.902 | +0.006 [-0.012, +0.024] | 0.440 / 0.432 |
| react_ida | shallow-1 | 0.75 | 135 | 0.634 | 0.665 | 0.889 | -0.030 [-0.064, -0.001] | 0.441 / 0.444 |

### Cost per scored prefix

| Method | seconds | likelihood evaluations |
|---|---|---|
| attention_belief | 0.001 | 0 |
| crowd | 0.000 | 0 |
| goal_recog | 0.121 | 165 |
| goal_recog_nopeers | 0.027 | 146 |
| insight_global | 0.000 | 0 |
