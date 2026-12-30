# Two controls for the goal-directed experiment: dev run (seeds 0-9)

Dev seeds only. Nothing here is pre-registered and no held-out seed was built, read or run. The
draft pre-registration that uses these numbers is `search-paper` `tpcds-controls-prereg.md` (not
frozen); the held-out script is `run_heldout.sh` (not run, seeds 230-239).

**Question.** In the goal-directed experiment (`tpcds-baselines-results.md`, held-out
0.39 against 0.10) the analyst G1 chooses moves by the likelihood family `goal_recog` assumes, at
the beta it assumes. Two controls:

- **A, the ranker.** On exactly `goal_recog`'s candidate pool, what does the Boltzmann likelihood
  add over a ranking that uses the history without any model of the analyst?
- **B, the analyst.** Does the lead hold for an analyst who pursues a whole destination but chooses
  moves by a rule the likelihood does not model?

## What was built (code `f96a755`, branch `controls`)

- **`pool_overlap`** (`controls.py`). At each prefix it takes the candidates
  `recognition._candidate_goals` builds for `goal_recog` and scores each by the number of
  (observed step, predicate) pairs in which a predicate of the candidate was in the analyst's
  filters: score(g) = sum over observed steps j, mistyped steps skipped, of |g ∩ s_j|, where s_j is
  the filter set after step j. Ties keep the pool's order, as in `goal_recog`. No likelihood, no
  beta, no action model. `pool_overlap@count:0` (secondary) is the same count against the current
  filters only, so it uses the pool and no history.
- **GR, the row-overlap analyst** (`policies.row_overlap`, family `GR`; the names G3 and G4 were
  taken by older families in `policies.py`). It has G1's moves, back rate 0.35, typo rate 0.04, cap
  of 40 steps and ending rule. Where G1 draws a move with probability proportional to
  exp(-3.87 x change in predicate mismatch), GR draws it with probability proportional to
  exp(400 x change in row overlap), where the row overlap is the Jaccard between the rows the
  filters select and the destination's rows over the whole table (what `process_sim._gain` and the
  arrival test compute). It never reads the predicate mismatch. A group move leaves the rows
  unchanged, so its gain is 0.
- **`goal_recog_matched` under GR** (`controls.recognise_rows`): the same pool ranked by GR's own
  likelihood, with its temperature told. Checked against the simulator's own move probabilities
  (tests, and 26 of 26 pool candidates on dev seed 0 against a brute-force computation).
- Neither control runs unless named: a sweep without `--methods` and without the GR family gives
  the points and `config.json` it gave before (test, and the comparison under "Checks").

## Choices made on dev, in the order they were made

**GR's temperature and gain** (`gr_sweep.py`, sessions only, no method scored; 240 sessions with a
destination per row). The rule, fixed before the table was read: of the grid, the temperature whose
share of mismatch-reducing moves is closest to G1's.

| analyst | gain | temperature | arrival | eligible sessions | share of filter/relax moves reducing the mismatch | first two moves | later moves | arrival step |
|---|---|---|---|---|---|---|---|---|
| G1 | predicate mismatch | 3.87 | .971 | 231 | .924 | .933 | .920 | 14.3 |
| GR | row Jaccard | 20 | .025 | 6 | .048 | .031 | .050 | 11.5 |
| GR | row Jaccard | 50 | .258 | 61 | .254 | .229 | .260 | 7.8 |
| GR | row Jaccard | 100 | .567 | 134 | .552 | .521 | .559 | 8.2 |
| GR | row Jaccard | 200 | .821 | 195 | .809 | .788 | .814 | 8.3 |
| **GR** | **row Jaccard** | **400** | **.933** | **222** | **.924** | .902 | .930 | 8.2 |
| GR | row Jaccard | 1000 | .992 | 236 | .991 | .977 | .995 | 8.0 |
| GR | log row Jaccard | 1 | .004 | 0 | .146 | .129 | .143 | |
| GR | log row Jaccard | 2 | .154 | 36 | .378 | .550 | .350 | 20.0 |
| GR | log row Jaccard | 3 | .417 | 98 | .598 | .798 | .552 | 15.3 |
| GR | log row Jaccard | 4 | .600 | 142 | .739 | .885 | .701 | 12.9 |
| GR | log row Jaccard | 6 | .746 | 177 | .845 | .927 | .824 | 12.1 |

- The suggested rule (softmax over the change in row Jaccard) is workable and is the one used:
  temperature 400, where the share of mismatch-reducing moves equals G1's (.924) and 93% of
  sessions arrive (G1: 97%). It needs a high temperature because the overlap is small until the
  last predicates are in (a first correct predicate raises it by .03-.14).
- The log gain was tried as the fallback in case the raw gain was degenerate. It was not needed and
  is not used: its directedness falls after the first moves and fewer sessions arrive.

**The `pool_overlap` variant** (`run_variants.sh`, G1 at beta-hat, the slice, n = 231 sessions;
`variants/variants_table.md`). Twelve variants: similarity `count` |g ∩ s|, `jaccard`
|g ∩ s| / |g ∪ s| or `precision` |g ∩ s| / |g|, summed over visited states with weight decay^age,
decay 0, .5, .8 or 1. The variant written down before this run was `jaccard` with decay .8. The
rule: the primary is the strongest variant on dev, so that the control is as hard for `goal_recog`
as a simple ranker can make it.

| similarity | decay 0 (current filters only) | .5 | .8 | 1 (no decay) |
|---|---|---|---|---|
| count | .163 | .333 | .340 | **.348** |
| jaccard | .165 | .195 | .268 | .281 |
| precision | .170 | .187 | .231 | .235 |

`goal_recog` .400, `attention_belief` .147, `insight_context` .146, `insight_generic` and
`insight_global` .130 in the same run. `goal_recog` is ahead of every variant (smallest difference
+.051, p = 1e-6, ten of ten seeds). Primary: `count` with no decay, which is also the simplest
(no parameter). Secondary: `count` with decay 0. `jaccard` and `precision` lose because they
penalise a candidate for predicates the analyst has not entered yet, and a destination two or more
steps away always has some.

## The dev run

`run_dev.sh`: one sweep (`env.sh`), G1 at beta 3.87 and GR at temperature 400, whole destinations
(24 plants of three or four predicates per database), `unique` sharing, 28 sessions per block (24
with a destination, 4 without), back 0.35, typo 0.04, cap 40, seven methods, seeds 0-9: 560
sessions. Slice: sessions with a destination that arrive, prefixes with one or more observed
actions and two or more steps before arrival. hit@5 (row Jaccard 0.5 or more with the destination,
top five) is averaged within a session, then across sessions. Differences are paired by session;
p is a two-sided Wilcoxon signed-rank test; intervals are 95%: a session bootstrap and a seed-level
bootstrap (seeds resampled, pooled mean recomputed), 2,000 resamples each. Full tables:
`analysis/tables.md` and the CSVs beside it; `analysis/verdicts.md` applies the draft rules to dev.

**Sessions**

| analyst | sessions with a destination | arrive | eligible sessions | eligible prefixes | prefixes per session | arrival step | mismatch-reducing moves (all / eligible) | eligible per seed |
|---|---|---|---|---|---|---|---|---|
| G1 beta 3.87 | 240 | 233 (.971) | 231 | 2,866 | 12.4 | 14.3 | .924 / .932 | 24 23 24 24 23 23 22 24 22 22 |
| GR 400 | 240 | 224 (.933) | 222 | 1,379 | 6.2 | 8.2 | .924 / .979 | 23 22 23 20 22 24 22 22 22 22 |

**hit@5** (session bootstrap interval; range of the ten per-seed means)

| method | G1 (n = 231) | per seed | GR (n = 222) | per seed |
|---|---|---|---|---|
| `goal_recog` | .400 [.357, .442] | .308-.474 | .326 [.276, .374] | .141-.499 |
| `goal_recog_matched` (oracle) | .400 (the same model at beta 3.87) | | .285 [.238, .334] | .098-.456 |
| `pool_overlap` | .348 [.306, .392] | .268-.454 | .316 [.266, .364] | .141-.454 |
| `pool_overlap@count:0` | .163 [.138, .188] | .099-.270 | .228 [.187, .271] | .085-.370 |
| `attention_belief` | .147 [.124, .168] | .099-.240 | .195 [.161, .230] | .088-.324 |
| `insight_generic` | .130 [.087, .173] | .043-.217 | .135 [.090, .185] | .045-.227 |
| `insight_global` | .130 [.087, .173] | .043-.217 | .135 [.090, .185] | .045-.227 |

`insight_generic` and `insight_global` have the same hits on these ten databases (the same plants
are in both top fives), so every difference against one equals the difference against the other.

**Paired differences**

| setting | difference | n | mean | Wilcoxon p | session bootstrap | seed-level bootstrap | seeds +/- |
|---|---|---|---|---|---|---|---|
| G1 | `goal_recog` - `pool_overlap` | 231 | +.051 | 1.1e-6 | [+.030, +.073] | [+.033, +.070] | 10/0 |
| G1 | `pool_overlap` - `insight_generic` | 231 | +.219 | 2.7e-10 | [+.157, +.280] | [+.172, +.269] | 10/0 |
| G1 | `goal_recog` - `insight_generic` | 231 | +.270 | 5.6e-15 | [+.212, +.327] | [+.233, +.308] | 10/0 |
| G1 | `pool_overlap` - `pool_overlap@count:0` | 231 | +.186 | 3e-20 | [+.152, +.219] | [+.159, +.212] | 10/0 |
| G1 | `pool_overlap@count:0` - `insight_generic` | 231 | +.033 | 1.2e-4 | [-.021, +.081] | [-.009, +.075] | 6/4 |
| GR | `goal_recog` - `insight_generic` | 222 | +.191 | 2.6e-6 | [+.119, +.258] | [+.110, +.264] | 8/2 |
| GR | `goal_recog` - `insight_global` | 222 | +.191 | 2.6e-6 | [+.119, +.258] | [+.110, +.264] | 8/2 |
| GR | `goal_recog` - `pool_overlap` | 222 | +.010 | .32 | [-.013, +.033] | [-.019, +.040] | 5/2 (3 ties) |
| GR | `pool_overlap` - `insight_generic` | 222 | +.181 | 3.8e-5 | [+.110, +.249] | [+.102, +.253] | 8/2 |
| GR | `goal_recog` - `attention_belief` | 222 | +.131 | 1.6e-12 | [+.096, +.165] | [+.095, +.167] | 10/0 |
| GR | `goal_recog` - `goal_recog_matched` | 222 | +.041 | .0047 | [+.010, +.070] | [+.018, +.062] | 9/1 |

**The ten per-seed differences** (seeds 0 to 9)

| setting | difference | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 | `goal_recog` - `pool_overlap` | +.039 | +.068 | +.070 | +.031 | +.017 | +.021 | +.117 | +.092 | +.033 | +.022 |
| G1 | `pool_overlap` - `insight_generic` | +.143 | +.126 | +.239 | +.208 | +.371 | +.323 | +.122 | +.148 | +.247 | +.263 |
| G1 | `goal_recog` - `insight_generic` | +.183 | +.194 | +.309 | +.239 | +.389 | +.344 | +.239 | +.240 | +.281 | +.285 |
| GR | `goal_recog` - `insight_generic` | +.183 | -.042 | +.234 | -.015 | +.096 | +.374 | +.259 | +.251 | +.249 | +.280 |
| GR | `goal_recog` - `insight_global` | +.183 | -.042 | +.234 | -.015 | +.096 | +.374 | +.259 | +.251 | +.249 | +.280 |
| GR | `goal_recog` - `pool_overlap` | +.000 | +.012 | +.045 | +.000 | +.000 | +.076 | +.079 | -.064 | -.068 | +.008 |
| GR | `pool_overlap` - `insight_generic` | +.183 | -.054 | +.189 | -.015 | +.096 | +.298 | +.180 | +.314 | +.317 | +.271 |

**The same plants under both analysts** (214 plants whose session is eligible under both)

| quantity | G1 | GR | GR - G1 | session bootstrap | seed-level bootstrap |
|---|---|---|---|---|---|
| `goal_recog` | .413 | .326 | -.087 | [-.147, -.027] | [-.164, -.014] |
| `pool_overlap` | .358 | .316 | -.041 | [-.100, +.019] | [-.128, +.034] |
| `pool_overlap@count:0` | .167 | .233 | +.065 | [+.023, +.108] | [+.010, +.118] |
| `attention_belief` | .152 | .198 | +.046 | [+.009, +.086] | [+.006, +.087] |
| `insight_generic` | .140 | .140 | 0 | | |
| lead `goal_recog` - `insight_generic` | +.273 | +.186 | -.087 | [-.147, -.027] | [-.164, -.014] |
| lead `goal_recog` - `pool_overlap` | +.055 | +.010 | -.045 | [-.075, -.014] | [-.080, -.010] |

**The pool** (the same for the three rankers at every prefix)

| setting | mean size | destination in the pool | in the top five when it is: `goal_recog` | `pool_overlap` | `goal_recog_matched` |
|---|---|---|---|---|---|
| G1 | 160 | .615 | .709 | .633 | .709 |
| GR | 148 | .648 | .581 | .537 | .492 |

## What dev shows

**Control A.** On `goal_recog`'s own pool, counting how long the analyst has kept each predicate
finds the destination in .348 of prefixes against `goal_recog`'s .400.

- The likelihood adds +.051 [+.030, +.073] over that count, in all ten seeds (+.017 to +.117).
- The count recovers 81% of `goal_recog`'s lead over history-free mining (+.219 of +.270).
- Reading only the current filters on the same pool gives .163, about what in-context deviation
  gives (.147). So the lead has three parts: the pool with the current filters (+.033 over
  mining, not reliable across seeds), the history used naively (+.186), the likelihood (+.051).
- The sentence in `tpcds-baselines-results.md` section 3, "the likelihood is what turns their list
  into a prediction", does not survive this control as written. Most of the gain comes from ranking
  the pool by the visited predicates; a Boltzmann model is not needed for it.

**Control B.** For an analyst who follows row overlap, the lead over history-free mining is
smaller and still clear, and the likelihood no longer adds to the naive count.

- `goal_recog` .326 against `insight_generic` and `insight_global` .135: +.191 [+.119, +.258].
  Eight of ten seeds are positive; seeds 1 and 3 are slightly negative (-.042, -.015).
- On the same plants the lead falls from +.273 under G1 to +.186 under GR (-.087 [-.147, -.027]),
  about a third. GR sessions are also shorter (below), so the fall is not the move rule's alone.
- `goal_recog` - `pool_overlap` is +.010 [-.013, +.033], p = .32. Under GR the Boltzmann
  likelihood is worth nothing over counting predicates.
- GR is as directed as G1 by the measure the temperature was matched on (.924 of filter and relax
  moves reduce the mismatch), but it is a different analyst (`analysis/gr_vs_g1_table.csv`):

  | | G1 | GR |
  |---|---|---|
  | step mix: filter / relax / group / back / mistyped | .449 / .019 / .145 / .229 / .158 | .589 / .012 / .011 / .229 / .159 |
  | log-probability per move under the recogniser's model (true destination) | -2.41 | -3.23 |
  | log-probability per move under GR's rule (true destination) | -60.9 | -1.68 |
  | the first destination predicate entered is the one whose rows overlap the destination most | .286 | .823 |

  GR almost never groups (a group move does not change the rows), enters the most selective
  predicate first, and arrives in 8.2 steps where G1 takes 14.3, so its sessions have half as many
  scored prefixes (6.2 against 12.4).

## Surprises

- **The simple ranker is close.** Before the run the expectation was that the likelihood carried
  the result. It carries +.05 of +.27.
- **The oracle is not a ceiling under GR.** `goal_recog_matched` with GR's own rule scores .285,
  below `goal_recog`'s .326 (-.041 [-.070, -.010], nine of ten seeds). The likelihood is exact
  (checked against the simulator), so this is a property of ranking this pool by it with a uniform
  prior, not an error: at temperature 400 a move is close to certain under any candidate one
  predicate away from the current filters, so shallow refinements outrank the three- and
  four-predicate destination. Knowing the analyst's rule does not help without a prior over
  candidate depth. Under G1 the oracle equals `goal_recog` by construction (the same model at the
  same beta), so there it says nothing either.
- **`insight_generic` and `insight_global` coincide** on dev seeds 0-9 (.130, the same sessions).
  On the baselines' held-out seeds they differed (.10 and .13).
- **GR sessions are short,** for the reason above. The comparison across analysts is therefore not
  at equal session length.
- **Mistyped steps are 16% of all steps, not 4%,** under both analysts. This is the existing noise
  rule: a back move drawn when there is nothing to go back to becomes a mistyped filter.

## Checks

- Tests: 70 passed at `dials` HEAD `9d1b87b` before the change (a pristine export); 79 passed
  after (the same 70 and 9 new in `tests/test_controls.py`).
- A sweep without `--methods` (every default method and ranker, G1 and G2, both sharing
  conditions, dev seed 0, two sessions per block; 2,965 points), three times under the pristine
  source and once under this branch (`regress.txt`): the branch's points equal two of the pristine
  runs in every column except `seconds`, and `config.json` differs only in `output`. The third
  pristine run differs from the other three runs in one cell, the in-result ranker `mdi` at one
  prefix (p10 .4 against .5). That cell is not reproducible in the pristine source itself.
- `goal_recog` on G1 reproduces the baselines' dev run: .400 on 231 sessions (dev3: 0.40).
- The sweep is reproducible: a copy of `run_heldout.sh` on dev seeds 0 and 1 (scratch output) gave the dev
  run's per-seed differences exactly. Its points differ from the dev run's only in the cost columns
  (`seconds`, `queries`) and in four oracle prefixes that timed out here and not there (below). The
  copy also refused five bad pre-registration files and a second run over its own output.
- The oracle under GR hit the 60 s per-call limit on 12 of 4,123 GR prefixes, 2 of them in the
  slice (one session). Those prefixes count as misses for the oracle. No other method timed out or
  failed. The dev run shared the machine with another run (load 50-65).

## Wall-clock

- Dev sweep: 33 min for 560 sessions at 9 workers, while another run used about 48 cores. The GR
  oracle is the slow method (1.1 s per prefix; `goal_recog` 0.12-0.15 s, `pool_overlap` 0.01-0.02 s).
- Mining the ten dev databases (already built): 6-7 min each, ten at a time, under the same load.

## Scripts

`env.sh` (the sweep both runs share), `build_dbs.py`, `gr_sweep.py`, `run_variants.sh`,
`variants_table.py`, `run_dev.sh`, `analyze.py`, `gr_vs_g1.py`, `verdicts.py`, `run_heldout.sh`
(held-out, not run).
