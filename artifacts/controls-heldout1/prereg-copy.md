# Two controls for the goal-directed experiment: pre-registration

**Frozen 2026-12-22, before any held-out run.** Code: `tpcds-destinations`, branch `controls`, commit `1d5783f`. No database for seeds 230–239 had been built and no method had run on them when this line was written. The protocol is the search-paper commit that made this line. After it, this file changes only by an appended, dated "Deviations" section.

This qualifies the goal-directed experiment: `tpcds-baselines-prereg.md` (frozen 2026-10-13) and `tpcds-baselines-results.md` (held-out seeds 110–119: `goal_recog` 0.39 against `insight_generic` 0.10 and `insight_global` 0.13, two or more steps before arrival).

**The question.** In that experiment the analyst G1 chooses each move with probability proportional to exp(−β × change in predicate mismatch) at β = 3.87. `goal_recog` ranks candidate destinations by the likelihood of the observed moves under the same family at the same β. So the 0.39 may partly reflect a recogniser that matches its simulator. The matched oracle does not isolate this (it is the same model), and G2 changes how directed the analyst is, not the rule it follows. Two controls do:

- **Control A, the ranker.** On exactly `goal_recog`'s candidate pool, how much does the Boltzmann likelihood add over a ranking that uses the history with no model of the analyst?
- **Control B, the analyst.** Does the lead over history-free mining hold for an analyst who pursues a whole destination but chooses moves by a rule the likelihood does not model?

## The benchmark

**Code:**
- `tpcds-destinations`, branch `controls` (from `dials` at `9d1b87b`), commit `1d5783f` (`src/` and `tests/` are those of `f96a755`, the commit the dev run used). Checked at the freeze: `git diff f96a755 1d5783f -- src tests` is empty, the 79 tests pass at `1d5783f`, and the dev hit rates, paired differences, Wilcoxon p-values, per-seed ranges and the C3 and C8 statistics below were recomputed independently from `artifacts/controls-dev1/sweep/points.csv.gz` and agree. The generator, `goal_recog`, the miners and the scoring are unchanged from `dials`; the branch adds `controls.py`, the `GR` policy, two options of `run.py` and `tests/test_controls.py`. With neither control requested a sweep gives the points and `config.json` it gave before (a test, and a default sweep under the pristine source and under the branch, `artifacts/controls-dev1/regress.txt`; tests: 70 passed before, 79 after).
- `query-data-predictor`, branch `process-model`, commit `3a2cdfd`.

**Data:** SF1, whole destinations (the `narrow` view, default plant strength, 24 plants of three or four predicates per database), as in the goal-directed experiment.

**Analysts** (both: back rate 0.35, typo rate 0.04, cap of 40 steps, a session ends when its display reaches the destination; 24 sessions with a destination and 4 without per database, `unique` sharing):
- **G1 at β̂ = 3.87,** unchanged. These are the sessions the goal-directed experiment would generate for the same seed.
- **GR, the row-overlap analyst** (`policies.row_overlap`). It has G1's moves (add or change a filter, relax one, group by an attribute; the snowflake predicate only to complete the destination). It draws a move a from state s with probability proportional to exp(400 × (g(s + a) − g(s))), where g is the Jaccard overlap between the rows the filters select and the destination's rows over the whole table (the quantity the arrival test uses). It recognises how much of what it wants is on screen and never reads which predicates are missing. A group move leaves the rows unchanged, so its gain is 0. Sessions without a destination walk uniformly over the same moves, as G1's do.

  The family is named `GR` because `G3` and `G4` are older families in `policies.py` (an insight-follower and a tuner; neither was part of the goal-directed experiment).

**Methods (seven):**
- `goal_recog` (β̂ = 3.87), `insight_generic`, `insight_global`, `attention_belief`: unchanged.
- **`pool_overlap`** (`controls.py`), the control ranker. At each prefix it takes the candidates `recognition._candidate_goals` builds for `goal_recog` (refinements of the last five visited states, other sessions' endpoints, the generic miner's top 100; at most 500) and scores each candidate g by

  score(g) = Σ over observed steps j of |g ∩ s_j|,

  where s_j is the set of filters after step j and mistyped steps are skipped. A predicate counts once for every step the analyst kept it. Ties keep the pool's order, as they do in `goal_recog`. It calls no likelihood and has no parameter.
- **`pool_overlap@count:0`,** secondary: the same count against the current filters only. It uses the pool and no history.
- **`goal_recog_matched`,** an oracle, reported and not decided on. Under G1 it is `goal_recog` (the same model at the same β). Under GR it ranks the pool by GR's own likelihood with the temperature told (`controls.recognise_rows`).

## Scoring

- **Slice,** as in the goal-directed experiment: `unique` sessions with a destination that arrive; prefixes with at least one observed action and at least two steps before arrival.
- **hit@5:** a top-five candidate matches the destination's rows with Jaccard ≥ 0.5 over the whole table. It is averaged within a session, then across sessions.
- **Differences** are paired by session. The test is the two-sided Wilcoxon signed-rank test over sessions, on the non-zero differences (as `run.verdicts`).
- **Intervals** are 95%: a session bootstrap of the mean difference and a seed-level bootstrap (the ten seeds resampled with replacement, the pooled session mean recomputed), 2,000 resamples each, generator seed 0. The ten per-seed differences are reported with every rule.
- **Across the two analysts** a plant is paired with itself: session i of a database pursues plant i under both, and the pairing uses the plants whose session is in the slice under both.
- `artifacts/controls-dev1/analyze.py` writes the tables and `verdicts.py` applies the rules below.

## Dev evidence (seeds 0–9)

**Runs,** all in `tpcds-destinations/artifacts/controls-dev1/` (`summary.md`):
- `gr_sweep/`: GR's temperature, sessions only, no method scored.
- `variants/`: twelve `pool_overlap` variants on G1.
- `sweep/` and `analysis/`: the sweep as specified here, code `f96a755`, 560 sessions.
- **Other results seen before this draft:** the goal-directed experiment's dev and held-out runs, and every later run of this project.

**How the two dev choices were made:**
- **GR's temperature.** The rule was fixed before the sweep was read: of the grid {20, 50, 100, 200, 400, 1000}, the temperature whose share of mismatch-reducing filter and relax moves is closest to G1's. At 400 the share is .924, equal to G1's, and 93.3% of sessions arrive (G1: 97.1%). A log-overlap gain was tried as a fallback in case the raw gain was degenerate. It was not needed and is not used.
- **The `pool_overlap` variant.** Twelve variants were run on dev (similarity `count`, `jaccard` or `precision`; decay 0, .5, .8 or 1 over the age of a visited state). The variant written down before the run was `jaccard` with decay .8 (.268). The primary is the strongest on dev, `count` with no decay (.348), so that the control is as hard for `goal_recog` as a simple ranker makes it. It is also the simplest of the twelve. `goal_recog` (.400) was ahead of all twelve.

**Sessions:**

| analyst | with a destination | arrive | in the slice | scored prefixes | per session | arrival step | mismatch-reducing moves |
|---|---|---|---|---|---|---|---|
| G1, β 3.87 | 240 | .971 | 231 | 2,866 | 12.4 | 14.3 | .924 |
| GR, 400 | 240 | .933 | 222 | 1,379 | 6.2 | 8.2 | .924 |

**hit@5:**

| method | G1 (n = 231) | GR (n = 222) |
|---|---|---|
| `goal_recog` | .400 | .326 |
| `goal_recog_matched` (oracle) | .400 | .285 |
| `pool_overlap` | .348 | .316 |
| `pool_overlap@count:0` | .163 | .228 |
| `attention_belief` | .147 | .195 |
| `insight_generic` | .130 | .135 |
| `insight_global` | .130 | .135 |

On these ten databases `insight_generic` and `insight_global` hit in the same sessions, so their rows are equal. On the goal-directed experiment's held-out seeds they were .10 and .13.

**Paired differences:**

| setting | difference | mean | Wilcoxon p | session bootstrap | seed-level bootstrap | seeds +/− | per-seed range |
|---|---|---|---|---|---|---|---|
| G1 | `goal_recog` − `insight_generic` | +.270 | 6e-15 | [+.212, +.327] | [+.233, +.308] | 10/0 | +.183 to +.389 |
| G1 | `goal_recog` − `pool_overlap` | +.051 | 1e-6 | [+.030, +.073] | [+.033, +.070] | 10/0 | +.017 to +.117 |
| G1 | `pool_overlap` − `insight_generic` | +.219 | 3e-10 | [+.157, +.280] | [+.172, +.269] | 10/0 | +.122 to +.371 |
| G1 | `pool_overlap` − `pool_overlap@count:0` | +.186 | 3e-20 | [+.152, +.219] | [+.159, +.212] | 10/0 | +.099 to +.251 |
| GR | `goal_recog` − `insight_generic` | +.191 | 3e-6 | [+.119, +.258] | [+.110, +.264] | 8/2 | −.042 to +.374 |
| GR | `goal_recog` − `insight_global` | +.191 | 3e-6 | [+.119, +.258] | [+.110, +.264] | 8/2 | −.042 to +.374 |
| GR | `goal_recog` − `pool_overlap` | +.010 | .32 | [−.013, +.033] | [−.019, +.040] | 5/2 | −.068 to +.079 |
| GR | `pool_overlap` − `insight_generic` | +.181 | 4e-5 | [+.110, +.249] | [+.102, +.253] | 8/2 | −.054 to +.317 |
| GR | `goal_recog` − `goal_recog_matched` | +.041 | .005 | [+.010, +.070] | [+.018, +.062] | 9/1 | −.037 to +.100 |
| same plants | lead `goal_recog` − `insight_generic`: GR − G1 (n = 214) | −.087 (+.186 vs +.273) | | [−.147, −.027] | [−.164, −.014] | | |

**What dev shows:**
- **Most of the lead does not need the likelihood.** Counting how long the analyst has kept each predicate, on `goal_recog`'s pool, scores .348 against `goal_recog`'s .400. That is 81% of the lead over `insight_generic` (+.219 of +.270).
- **The likelihood adds a small, consistent amount under G1:** +.051, positive in all ten seeds.
- **The history is what matters, not the pool alone.** The same count on the current filters only scores .163, near `attention_belief` (.147).
- **The lead holds for the row-overlap analyst, smaller:** +.191 under GR against +.273 for the same plants under G1. Two of ten seeds are slightly negative under GR (−.042, −.015).
- **Under GR the likelihood adds nothing to the count:** +.010 [−.013, +.033].
- **The oracle is not a ceiling under GR.** Ranking the pool by GR's own rule scores .285, below `goal_recog`. The likelihood is exact (checked against the simulator's move probabilities). At temperature 400 a move is close to certain under any candidate one predicate from the current filters, so with a uniform prior shallow refinements outrank the three- and four-predicate destination.
- **GR is as directed as G1 and a different analyst.** The recogniser's model gives GR's moves a log-probability of −3.23 per move under the true destination, against −2.41 for G1's. GR almost never groups (1% of steps against 15%), enters the predicate whose rows overlap the destination most first (82% against 29%), and arrives in 8.2 steps against 14.3.

## Held-out protocol (run once)

**Databases.** Fresh seeds 230–239, named by no earlier pre-registration (those used 100–229). At drafting no database for these seeds exists under any `data/` directory of `tpcds-destinations`.

**Run:**

```sh
# from the tpcds-destinations controls worktree, at the frozen commit, with this file frozen and committed
PREREG=tpcds-controls-prereg.md \
  WORKERS=48 artifacts/controls-dev1/run_heldout.sh
```

- **Environment:** `PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, set by `env.sh`; the interpreter is the main checkout's `.venv`, the source is the worktree's.
- **Databases first, one at a time:** `build_dbs.py` builds and mines the ten databases in one process and the sweep does not start until it returns.
- **The sweep** (`env.sh`), one command:

  ```sh
  python -m tpcds_destinations.run --output artifacts/controls-heldout1/sweep --sf 1 \
    --seeds 230 231 232 233 234 235 236 237 238 239 --betas 3.87 --families G1 GR \
    --row-beta 400 --row-gain jaccard --sharing unique --p-back 0.35 --p-typo 0.04 --rankers --workers 48 \
    --methods insight_global attention_belief insight_generic goal_recog goal_recog_matched pool_overlap pool_overlap@count:0
  ```

  560 sessions: 10 seeds × 2 analysts × 28.
- **Analysis:** `analyze.py` into `artifacts/controls-heldout1/analysis/`, then `verdicts.py` into `analysis/verdicts.md`.
- **Guards:**
  - `build_dbs.py` refuses seeds 100+ without a pre-registration that has a `**Frozen` line;
  - the script refuses a `**Frozen` line that names no commit, a commit that is not the worktree's HEAD or an ancestor of it, and any difference in `src/` or the run scripts between that commit, HEAD and the working tree;
  - the script refuses to run when `artifacts/controls-heldout1/` exists. `RESUME=1` continues an interrupted sweep (finished sessions are kept) and still refuses once the points or an analysis exist. A resume is a deviation and is reported as one.
- **Tested:** a copy of the script with dev seeds 0 and 1 and a scratch output directory ran through all three stages (8.6 minutes at 8 workers on a loaded machine). Its per-seed differences equal the dev run's for those seeds, and its points differ from the dev run's only in the cost columns and in four oracle prefixes that timed out in one run and not in the other. It accepted a frozen commit that is HEAD and one that is an ancestor of HEAD with the same `src/` and scripts. The copy refused a missing pre-registration, one without a `**Frozen` line, one whose line names no commit, an unknown commit and a commit with different scripts, and it refused to run again over its own output. `RESUME=1` was not exercised. The script itself has not been run.

**Thresholds.** A directional threshold is half the dev difference, rounded towards zero to two decimals. Three rules take a threshold from elsewhere: C1 keeps the baselines' H1 threshold (0.10), C3's margin is one half by definition, and C7 takes C2's threshold so that one rule reads both analysts.

**Power.** Held-out has as many sessions as dev, so held-out SEs equal dev's (the session-bootstrap interval's width over 3.92). Power is the chance of a pass if the held-out effect equals dev's.

| Rule | Dev | SE | Threshold | Power |
|---|---|---|---|---|
| C1 G1: `goal_recog` − `insight_generic` | +.270 | .029 | ≥ +.10 | > .99 |
| C2 G1: `goal_recog` − `pool_overlap` | +.051 | .011 | ≥ +.02 | > .99 |
| C3 G1: share of the lead `pool_overlap` recovers | .81; +.084 above the half-way point | .018 | ≥ .5, interval above 0 | > .99 |
| C4 G1: `pool_overlap` − `insight_generic` | +.219 | .031 | ≥ +.10 | > .99 |
| C5 GR: `goal_recog` − `insight_generic` | +.191 | .035 | ≥ +.09 | > .99 |
| C6 GR: `goal_recog` − `insight_global` | +.191 | .035 | ≥ +.09 | > .99 if the two miners coincide again; about .98 if `insight_global` is .03 higher, as on seeds 110–119 |
| C7 GR: `goal_recog` − `pool_overlap` | +.010 | .012 | ≥ +.02 | about .16 (expected to fail) |
| C8 lead under GR − lead under G1 | −.087 | .031 | ≤ −.04, upper bound < 0 | about .80 (flagged) |

The session bootstrap does not capture variation between seed sets. The seed-level intervals above are wider for the GR rules (C5: [+.110, +.264]) and still clear of the thresholds.

**Selection.** `pool_overlap` is the best of twelve variants on dev, so its held-out hit rate is expected to be somewhat lower than .348. That makes C2 easier to pass than its power says and C3 and C4 harder.

**Runtime estimate.** Building and mining ten databases one at a time is the long part: about 5 minutes each on an idle server (`tpcds-dials-profiles-prereg.md`), so about 50 minutes; under load, mining alone took 6–7 minutes per database. The dev sweep took 33 minutes at 9 workers while another run used about 48 cores, which is about 5 CPU-hours; at 48 workers on an idle machine the sweep should take 8–12 minutes. The analysis takes under a minute. Estimate 1 hour to 1 hour 15 minutes in all.

## Hypotheses

hit@5 on the slice, seeds 230–239. A difference rule passes when the mean paired difference meets the threshold and the Wilcoxon test gives p < .05. Each rule gets its own verdict.

| # | Rule | Dev | Expectation |
|---|---|---|---|
| C1 | G1 at β̂: `goal_recog` − `insight_generic` ≥ +0.10, p < .05 (the baselines' H1 again, on a third set of seeds) | +.270 [+.212, +.327] | pass |
| C2 | G1 at β̂: `goal_recog` − `pool_overlap` ≥ +0.02, p < .05 (the likelihood adds to a naive ranking of the same pool) | +.051 [+.030, +.073], ten of ten seeds | pass |
| C3 | G1 at β̂: `pool_overlap` recovers at least half of the lead of `goal_recog` over `insight_generic` ((`pool_overlap` − `insight_generic`) / (`goal_recog` − `insight_generic`) ≥ 0.5), and the 95% session-bootstrap interval of `pool_overlap` − (`goal_recog` + `insight_generic`) / 2 lies above 0 | share .81; +.084 [+.046, +.118] | pass |
| C4 | G1 at β̂: `pool_overlap` − `insight_generic` ≥ +0.10, p < .05 (the pool with a naive use of the history beats history-free mining) | +.219 [+.157, +.280] | pass |
| C5 | GR: `goal_recog` − `insight_generic` ≥ +0.09, p < .05 (the lead holds for an analyst the likelihood does not describe) | +.191 [+.119, +.258], eight of ten seeds | pass |
| C6 | GR: `goal_recog` − `insight_global` ≥ +0.09, p < .05 | +.191 [+.119, +.258] | pass |
| C7 | GR: `goal_recog` − `pool_overlap` ≥ +0.02, p < .05 (the likelihood adds to the naive ranking for that analyst too) | +.010 [−.013, +.033], p = .32 | **expected to fail** |
| C8 | The lead `goal_recog` − `insight_generic` under GR minus the same lead under G1, paired by plant: ≤ −0.04 with the 95% session-bootstrap upper bound < 0 (the lead is smaller for the analyst the likelihood does not describe) | −.087 [−.147, −.027] | pass, uncertain (power about .80) |

**Composite readings:**
- **"The lead is not only the recogniser matching its simulator"** holds when C5 and C6 pass.
- **"Most of the lead does not need the likelihood"** holds when C3 and C4 pass.
- **"The likelihood adds to the lead when the analyst follows it, and not otherwise"** holds when C2 passes and C7 fails.
- **"Part of the lead goes with the simulator's move rule"** holds when C8 passes.

**Descriptive (no verdict):**
- **D1:** hit@5 of all seven methods under both analysts, with session and seed-level intervals and per-seed ranges.
- **D2:** every paired difference in `analysis/pairs.csv` with its ten per-seed values, including `pool_overlap` − `insight_generic` and − `insight_global` under GR (dev: +.181) and `goal_recog` − `attention_belief` under GR (dev: +.131).
- **D3:** the secondary ranker: `pool_overlap` − `pool_overlap@count:0` (dev: +.186 under G1, +.088 under GR) and `pool_overlap@count:0` − `insight_generic` (dev: +.033 under G1, interval includes 0).
- **D4:** the oracle under GR against `goal_recog` (dev: −.041).
- **D5:** arrival rates, sessions and prefixes in the slice, and the share of mismatch-reducing moves per analyst.
- **D6:** pool size, the share of prefixes whose pool holds the destination (dev: .615 and .648), and how often each ranker puts it in the top five when it does.
- **D7:** the same plants under both analysts, per method.
- **D8:** cost per prefix and any method timeout or failure.

## What a result would mean

- **C1 passes:** the headline replicates on a third set of seeds. If it fails, nothing below can be read and the goal-directed result itself is in question.
- **C2, C3 and C4 pass:** the paper must attribute the lead correctly. On the recogniser's pool, a count of the visited predicates gives most of the lead over history-free mining, and the Boltzmann likelihood adds a few points on top. "The likelihood turns the miners' list into a prediction" (`tpcds-baselines-results.md`, section 3) is replaced by "ranking data-proposed candidates by the history does; the likelihood adds about .05 for an analyst who follows it".
- **C2 fails:** the likelihood does not reliably beat the count even for its own simulator, and `goal_recog` should be described as one ranker of the pool among others.
- **C3 fails while C4 passes:** the count beats mining but the likelihood carries more than half of the lead; the paper keeps the likelihood as the main ingredient and reports the count as a strong, simpler baseline.
- **C5 and C6 pass:** the lead over history-free mining does not depend on the analyst choosing moves by the recogniser's likelihood. The paper can say that the goal-directed result holds for a second goal-directed analyst, with the size it has there.
- **C5 or C6 fails:** the goal-directed result is specific to an analyst who follows the recogniser's model, and the paper must say so wherever it reports the 0.39.
- **C7 fails (expected):** for the row-overlap analyst the likelihood is worth nothing over the count. Together with C2, the likelihood's contribution is tied to the simulator's move rule; the contribution of the pool and the history is not.
- **C7 passes:** the likelihood adds to the count under both analysts, and the dev result under GR was noise.
- **C8 passes:** the lead is smaller for the analyst the likelihood does not describe. The paper reports both sizes and does not present the G1 figure as the size of the effect for goal-directed analysts in general.
- **C8 fails:** the two leads are not shown to differ. GR sessions are half as long, so a difference would not have been the move rule's alone in any case.

## Known caveats, decided before the held-out run

- **One alternative analyst.** GR is one rule the likelihood does not model. It is still a simulated analyst who pursues a planted destination and enters its predicates; C5 and C6 say nothing about analysts who are not goal-directed (G2, goal switching, the log-fitted profiles).
- **GR was tuned to G1's directedness,** not to any log. The temperature 400 is chosen so that the share of mismatch-reducing moves equals G1's.
- **The two analysts differ in more than the move rule's form.** GR almost never groups, prefers the most selective predicate, and has half as many scored prefixes per session. C8 compares leads at unequal session length.
- **`pool_overlap` shares the pool with `goal_recog`.** Control A isolates the ranking, not the proposals. The pool holds the destination in 62–65% of scored prefixes on dev, and both rankers are bounded by that.
- **`pool_overlap` was chosen on dev** as the best of twelve variants (see Selection).
- **The oracle under GR is not a ceiling** (dev). It is reported and no rule uses it. It can hit the 60-second per-call limit on a loaded machine (12 of 4,123 GR prefixes on dev, 2 of them in the slice); such prefixes count as misses for the oracle and are reported.
- **`insight_generic` and `insight_global` coincided on dev,** so C5 and C6 have the same dev value. They need not coincide on held-out.
- **One β (3.87), one temperature (400), one plant strength, `unique` sharing.**
- **No further dev tuning** after `artifacts/controls-dev1`.

## Ground rules

- Everything is run once, by the command above.
- No method, analyst, parameter, slice or rule changes after this file is frozen and committed.
- Numbers are read from `artifacts/controls-heldout1/analysis/` (`tables.md`, `pairs.csv`, `across.csv`, `verdicts.md`).
- Every rule's verdict is reported, with the expectation stated here beside it.
- Any departure from this file is written in a dated "Deviations" section.
