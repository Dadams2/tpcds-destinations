# Process-model analysts on shallow plants (GP v2): pre-registration

**Frozen 2026-11-16, before any held-out run.** The protocol is the search-paper commit that made this line. After it, this file changes only by an appended, dated "Deviations" section.

This follows `process-model-plan.md` (phases 4–5) and the three phase notes: `process-model-length.md`, `process-model-directed.md` and `process-model-shallow.md`.

**The question.** Under analyst behaviour fitted to real logs, does the trajectory tell the recogniser where a directed analyst is heading, compared with history-free mining and with local heuristics? Destinations are shallow: one or two predicates, the depth real logs show.

## The benchmark

**Code:**
- `tpcds-destinations`, branch `process-model`, commit `0373e4d` (dev2 ran at `a2343dd`; `0373e4d` adds the held-out script's realisation settings, a test and the dev2 outputs, with no change to the generator or the analysis);
- `query-data-predictor`, branch `process-model`, commit `3a2cdfd`.

**Analysts (GP v2).** `tpcds_destinations.process_sim` realises a per-source process model on a planted database.

- **Per-profile length model** (`process_sim.LENGTH_MODEL`). Model files are in `query-data-predictor/artifacts/`:

  | Profile | Length model | File | SHA-256 |
  |---|---|---|---|
  | REACT-IDA | geometric stop | `process-model-v1/model-react_ida.json` | `184e46723e3e86a372f4f75a77ad8280f3f2549a3b2f196f57944d40e3c07798` |
  | RDA | geometric stop | `process-model-v1/model-rda.json` | `b0170fa7456f7392fc7598496a0865da4e980c5f913b8bf1d7ec1ce6f7de4bd5` |
  | trivago | geometric stop | `process-model-v1/model-trivago.json` | `7f7855a75e62c377b74677bef68a16813133d8fccd96bcad1c8f527f5b0672c2` |
  | SQLShare | semi-Markov log-normal | `process-model-v2-length-lognormal/model-sqlshare.json` | `b929a7cfc55306b52fd3905d9b7baad28e5ccbf762057e29e6889ddf1d7aa14c` |
  | ESW | semi-Markov log-normal | `process-model-v2-length-lognormal/model-esw.json` | `94bbea77172a502577a3266f7e88a962bf215f4e97151f493c53289c378d934a` |

  Target depths come from `directed-v1/directed.json` (`depths_all`, SHA-256 `f7b1693f0eb60dc97edf53e2cfc6fee4f0aaed1d43e755ad4b08538fe31a9b53`). The real-log steps the grounding check reads, `exploration-logs-v2/steps.parquet`, have SHA-256 `6e3cd98905f21bab4ce2b3bb9cff38f80d4f7225708e00392a50b4e48be9ab67`. All hashes were checked at freeze.
- **Directed share:** a setting, not a measurement. Every session pursues a planted target with probability 0.25, 0.5 or 0.75; Phase 2 found no per-session test that identifies directed sessions.
- **Realisation on TPC-DS** (`--process-infeasible skip`, `process_sim.STEP_CAP`):
  - **Infeasible actions are skipped.** When the drawn action has no concrete move in the current state, the step happens without changing the state and reads as a `view`. The model's chain continues from the action it drew. Sessions never end early only because no move exists.
  - **Backtracks** (`backtrack`, `switch`) can return to any earlier display, meaning its filters and grouping, as the logs read them.
  - **Step cap:** the real log's 99th-percentile session length, and never below 60. That is 157 for ESW and 60 for the other profiles.

**Arms** (`shallow.py`; 24 two-predicate plants per seed, each a significant pattern):
- **shallow-1:** sessions start inside a plant's context, one predicate to go;
- **shallow-2:** sessions start empty, two predicates to go;
- **whole:** the narrow databases' full plants; arrival only.

Undirected sessions start the same way as directed ones.

**Profiles:** REACT-IDA, SQLShare, RDA and ESW are primary. ESW stays primary because its realised session lengths are within bound after the drift fix (length KS 0.07). Trivago also runs, but its results stay internal until its licence is settled.

**Methods:** `goal_recog`, `insight_global`, `insight_generic`, `attention_belief`, `predicate_relax`, `current`, `random`.

## Scoring (`tpcds_destinations.gp_eval`)

- **Directed sessions** are scored against their planted target whether they arrive or not.
  - A session's end is its arrival step, or its last step if it never arrives.
  - Its score for a method is the mean hit@5 (Jaccard ≥ 0.5) over prefixes with at least one observed step and at least two steps before the end.
  - Sessions with no such prefix are left out.
- **Undirected sessions:**
  - **False-destination rate:** the mean over prefixes (at least one observed step) of "a top-5 candidate matches some plant".
  - **Separation:** the AUROC of `goal_recog`'s top score between directed and undirected sessions, using the same prefixes as for directed sessions.
- **Statistics:**
  - differences are paired by session, with a session bootstrap (2,000 resamples, seed 0);
  - a directional rule passes when the point estimate meets the threshold and the 95% interval's lower bound is above 0;
  - **the primary analysis pools the three directed shares** within each profile and arm. Directed-session scores depend on the share only through sampling. Per-share results are secondary.

## Dev evidence (seeds 0–9)

These are the only GP v2 evaluations run. They are in `tpcds-destinations/artifacts/`.

**Runs:**
- `gp-v2-dev/`: the first grid (v1 realisation). 30 sessions per block; 5 profiles × 2 arms × 3 shares; 9,000 sessions in total.
- `gp-v2-drift/`: generated-only sessions for choosing the realisation. Whole arm, share 0.5, 1,000 sessions per profile and mode.
- **`gp-v2-dev2/`: the same grid after the drift fix.** This is the basis of the rules below; analysis in `analysis/cells.csv`.

**Other dev runs seen before this draft:** the Phase 3 arm runs (seeds 0–2), a 20-session pilot, and the v1 defaults checks.

### Realisation: the drift fix

Realised undirected sessions (whole arm, share 0.5) against their real log. The bounds are length KS ≤ 0.10 and action-mix TV ≤ 0.06.

| Profile | Length KS before | Length KS after | Mix TV before | Mix TV after | Median length (real / before / after) |
|---|---|---|---|---|---|
| REACT-IDA | .199 | **.058** | .181 | **.025** | 6 / 4 / 6 |
| SQLShare | **.024** | **.024** | .166 | .216 | 3 / 3 / 3 |
| RDA | .123 | .109 | .092 | .087 | 5 / 4 / 4 |
| ESW | .188 | **.073** | .134 | .117 | 38.5 / 35 / 35 |
| trivago | **.083** | **.075** | **.050** | **.048** | 5 / 4 / 4 |

"Before" is v1's realisation (redraw infeasible actions; 60-step cap). "After" is skip, the step caps, and backtracks to earlier displays.

**Choosing skip over end.** The candidates were redraw (v1), skip and end. With the other two changes in place, skip had the lowest or equal length KS on every profile. End shortened sessions badly: REACT-IDA KS .113, ESW .186, SQLShare .111. Skip also had the lowest mix TV on every profile except SQLShare, where redraw was .166 against skip's .216.

**Counts** (undirected sessions, whole arm):

| | REACT-IDA | SQLShare | RDA | ESW | trivago |
|---|---|---|---|---|---|
| infeasible draws per step, v1 (redrawn) | .126 | .068 | .015 | .024 | .015 |
| skipped steps per step, after | .018 | .125 | .019 | .012 | .017 |
| sessions that would end early under "end" | .071 | .181 | .053 | .315 | .059 |
| sessions reaching the step cap | 0 | .010 | 0 | .008 | 0 |

**Why REACT-IDA moved most.** In v1, a backtrack could only return to an earlier filter state. Most REACT-IDA backtracks return to an earlier display after a grouping, so v1 found them infeasible 13% of the time and redrew them, and a redraw could draw `stop`. That cost REACT-IDA its backtracks (13% realised against 29% real) and shortened its sessions.

**Why the remaining bounds are missed** (not tuned further):
- **SQLShare, mix TV .216.** `pivot` and `tune` change an existing predicate. Real SQLShare queries carry predicates from the first statement, but TPC-DS sessions start empty, so 12.5% of steps have nothing to pivot or tune and are skipped as views. Realised: `view` .58 against .40 real, `pivot` .06 against .16, `tune` .00 against .05.
- **RDA, length KS .109 and mix TV .087.** RDA's geometric stop depends on result size, and catalogue-search sizes do not transfer to TPC-DS: sessions are slightly shorter (75th percentile 6 against 8). Its `jump` (query rewriting) is realised as random multi-predicate changes, which partly read back as `add` (.09 jump against .14 real; .11 add against .08).
- **ESW, mix TV .117.** Realised sessions browse more (.35 against .28) and restart less (.04 against .08). On TPC-DS a `browse` is always possible, while a `restart` needs a new table, which TPC-DS's single fact view does not have.

### Results

**hit@5, directed sessions, shares pooled.** n is the number of scored sessions.

| arm | profile | n | `goal_recog` | `insight_global` | `attention_belief` | `predicate_relax` | `current` |
|---|---|---|---|---|---|---|---|
| shallow-2 | REACT-IDA | 321 | .072 | .069 | .053 | .010 | .010 |
| shallow-2 | SQLShare | 192 | .106 | .042 | .064 | .014 | .007 |
| shallow-2 | RDA | 309 | .069 | .071 | .058 | .021 | .012 |
| shallow-2 | ESW | 485 | .235 | .076 | .069 | .025 | .012 |
| shallow-2 | trivago (internal) | 328 | .078 | .088 | .056 | .017 | .012 |
| shallow-1 | REACT-IDA | 279 | .479 | .079 | .883 | .159 | .194 |
| shallow-1 | SQLShare | 184 | .524 | .043 | .474 | .089 | .062 |
| shallow-1 | RDA | 257 | .491 | .101 | .360 | .112 | .073 |
| shallow-1 | ESW | 473 | .351 | .074 | .165 | .044 | .031 |
| shallow-1 | trivago (internal) | 312 | .495 | .093 | .330 | .101 | .056 |

**Paired differences, shares pooled.** The first grid's values are in brackets.

| arm | profile | comparison | dev2 [95% CI] | (first grid) |
|---|---|---|---|---|
| shallow-2 | ESW | `goal_recog` − `insight_global` | +.159 [+.125, +.194] | (+.130) |
| shallow-2 | SQLShare | `goal_recog` − `insight_global` | +.064 [+.018, +.111] | (+.092) |
| shallow-2 | RDA | `goal_recog` − `insight_global` | −.002 [−.044, +.039] | (+.020) |
| shallow-2 | REACT-IDA | `goal_recog` − `insight_global` | +.003 [−.035, +.041] | (+.013) |
| shallow-2 | trivago | `goal_recog` − `insight_global` | −.010 [−.051, +.031] | (−.012) |
| shallow-1 | ESW | `goal_recog` − `attention_belief` | +.186 [+.158, +.215] | (+.152) |
| shallow-1 | RDA | `goal_recog` − `attention_belief` | +.131 [+.093, +.172] | (+.129) |
| shallow-1 | SQLShare | `goal_recog` − `attention_belief` | +.050 [+.011, +.091] | (+.044) |
| shallow-1 | REACT-IDA | `goal_recog` − `attention_belief` | −.404 [−.456, −.352] | (−.431) |
| shallow-1 | trivago | `goal_recog` − `attention_belief` | +.164 [+.126, +.207] | (+.166) |

**Other dev2 evidence:**
- **Separation (AUROC):** 0.26–0.56 on shallow-2 and 0.39–0.52 on shallow-1, pooled; 0.23–0.62 per share.
- **False destinations on undirected sessions:**
  - `insight_global`: 0.83–0.93 in every cell;
  - `goal_recog`: .03–.43 on shallow-2 and .16–.70 on shallow-1;
  - `goal_recog` − `insight_global` on shallow-2, per profile and share: −.40 to −.89, with every upper bound at or below −.27.
- **Arrival rate of directed sessions** (generated, share 0.5):

  | | REACT-IDA | SQLShare | RDA | ESW | trivago |
  |---|---|---|---|---|---|
  | whole | .004 | .000 | .002 | .006 | .000 |
  | shallow-2 | .012 | .012 | .010 | .063 | .002 |
  | shallow-1 | .185 | .047 | .132 | .140 | .061 |

## Held-out protocol (run once)

**Databases.** Fresh seeds 180–189, which no earlier pre-registration used: shallow databases built and mined, with no method run on them.

**Run:**

```sh
# from the tpcds-destinations process-model worktree, with this file frozen and committed
PREREG=tpcds-gp-prereg.md \
  artifacts/gp-v2-dev/run_heldout.sh
```

- **Cells:** 60 sessions per block. Each profile × arm × share cell is 600 sessions, so 1,800 per profile and arm with shares pooled, and 18,000 scored sessions in all.
- **Generated-only:** sessions at share 0.5 for arrival and grounding, 1,000 per profile and arm.
- **Realisation:** the same as dev2.
- **Output:** `artifacts/gp-v2-heldout1/`.
- **Guards:** `run.py` and `process_sim generate` refuse seeds 100+ for GP v2 without `--prereg`.

**Power** at 1,800 sessions per profile and arm. The SD and scored-session rate are from dev2. Power is for the rule as a whole: the threshold met and the lower bound above 0.

| Rule | Dev2 effect | SD | Scored sessions needed (lower bound > 0, 80%) | Expected scored sessions | SE | Power |
|---|---|---|---|---|---|---|
| H1a | +.159 | .388 | 47 | 970 | .0125 | > .99 |
| H1b | +.064 | .321 | 195 | 384 | .0164 | about .92 |
| H2a | +.186 | .315 | 23 | 946 | .0102 | > .99 |
| H2b | +.131 | .324 | 48 | 514 | .0143 | about .98 |
| H2c | +.050 | .275 | 239 | 368 | .0143 | about .90 |

The rules expected to fail (H1c, H1d, H2d) have dev2 effects of −.002, +.003 and −.404. With an SE of about .014, they can detect an effect of +.03 or more.

**Runtime estimate.** dev2 took about 5,900 s for 9,000 sessions with 24 workers. Held-out is twice the sessions plus mining 10 databases (about 5 minutes each), so about 2.5–4 hours with 48 workers on the server, depending on its load.

## Hypotheses

Hit@5 on directed sessions, shares pooled, per profile. Thresholds sit one to three SEs below the dev2 effects. Rules expected to fail use +0.03.

| # | Rule | Dev2 | Expectation |
|---|---|---|---|
| H1a | ESW, shallow-2: `goal_recog` − `insight_global` ≥ +0.12 | +.159 | pass |
| H1b | SQLShare, shallow-2: `goal_recog` − `insight_global` ≥ +0.04 | +.064 | pass |
| H1c | RDA, shallow-2: `goal_recog` − `insight_global` ≥ +0.03 | −.002 | fail |
| H1d | REACT-IDA, shallow-2: `goal_recog` − `insight_global` ≥ +0.03 | +.003 | fail |
| H2a | ESW, shallow-1: `goal_recog` − `attention_belief` ≥ +0.15 | +.186 | pass |
| H2b | RDA, shallow-1: `goal_recog` − `attention_belief` ≥ +0.10 | +.131 | pass |
| H2c | SQLShare, shallow-1: `goal_recog` − `attention_belief` ≥ +0.03 | +.050 | pass |
| H2d | REACT-IDA, shallow-1: `goal_recog` − `attention_belief` ≥ +0.03 | −.404 | **fail** |
| H3 | Separation, each of the four primary profiles, shallow-2: AUROC ≥ 0.60 | 0.26–0.56 | **fail** in all four |
| H4 | False destinations, each primary profile and share, shallow-2: `goal_recog` − `insight_global` ≤ −0.20 | −.40 to −.89 | pass. The miners never abstain, so this is close to certain and is reported for completeness. |

**H2's comparator is fixed to `attention_belief`,** the strongest local heuristic on dev in every profile. `predicate_relax` and `current` are reported as secondary.

**Later work, not tested here.** Abstention through the null-hypothesis recogniser (`recog@P0:n`). H3 only records that `goal_recog`'s confidence does not separate the two kinds of session.

**Descriptive (no verdict):**
- **D1:** the arrival rate of directed sessions at whole plants, per profile. Dev2: 0–0.6%.
- **D2:** realised undirected sessions against their real log, with length KS and mix TV per profile against the bounds 0.10 and 0.06. Dev2:
  - REACT-IDA and trivago meet both;
  - SQLShare and ESW meet length only;
  - RDA misses both narrowly.
- **D3:** every rule per share (0.25, 0.5, 0.75), with each source's lower bound on its non-random share from Phase 2: REACT-IDA .27, SQLShare .21, RDA .66, ESW .01, trivago .14.
- **D4:** the counts of skipped steps and capped sessions per profile.
- **Trivago,** internal only:
  - shallow-2: `goal_recog` − `insight_global` ≥ +0.03 (dev2 −.010);
  - shallow-1: `goal_recog` − `attention_belief` ≥ +0.13 (dev2 +.164).

## What a result would mean

- **H1a–b and H2a–c pass:** under behaviour fitted to SQLShare, RDA and ESW, the trajectory locates a shallow destination better than history-free mining and better than the strongest local heuristic, without the analyst ever arriving.
  - This is the paper's first destination result grounded in real-log behaviour.
  - It covers one- and two-predicate destinations only.
- **H1c–d and H2d fail as expected:**
  - Under REACT-IDA behaviour, which is mostly looking, grouping and backtracking, `attention_belief` wins on shallow-1.
  - On shallow-2, nothing beats history-free mining under REACT-IDA or RDA behaviour.
- **H3 fails as expected:** `goal_recog`'s confidence does not tell whether a session has a target. This agrees with Phase 2: directedness is not visible in moves.
- **D1:** under real-log behaviour, whole plants are essentially never reached. The TPC-DS result (0.39 vs 0.10) stays a claim about an analyst who approaches a destination predicate by predicate.
- **H1a–b or H2a–c fail on held-out:** the dev gains came from the seeds, and the paper reports no grounded gain.

## Known caveats, decided before the held-out run

- **SQLShare stays a primary profile** although its realised action mix misses the bound (TV .216 against 0.06). Its queries start with predicates and TPC-DS sessions start empty, so 12.5% of its steps have nothing to pivot or tune and become views. Its sessions are not started with a random predicate; that would change what "two to go" means for that profile.
- **RDA stays a primary profile** although its realised sessions miss both bounds narrowly (length KS .109, mix TV .087).
- **No further dev tuning** after the dev2 grid.
