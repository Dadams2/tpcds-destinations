# Rationality dial for process-model analysts (GP β): pre-registration

**Frozen 2026-11-24, before any held-out run.** The protocol is the search-paper commit that made this line. After it, this file changes only by an appended, dated "Deviations" section.

This extends `tpcds-gp-prereg.md` (GP v2, frozen at `d44a0b6`) and its results, `tpcds-gp-results.md`.

**The question.** GP v2 found that the trajectory locates a shallow destination under some fitted behaviours (ESW, RDA) and not under others (REACT-IDA, SQLShare on held-out). Is that a property of how purposefully the analyst moves? We hold the fitted action process fixed and turn one dial: how strongly a directed analyst's concrete moves favour its target. If the recogniser's advantage is real, it should vanish when moves ignore the target and grow as they follow it.

## The benchmark

**Code:**
- `tpcds-destinations`, branch `process-model`, commit `c41c9b3` (the dial is `aa19c3f`; `c41c9b3` adds the dev grid's outputs and the held-out script, with no change to the generator or the analysis);
- `query-data-predictor`, branch `process-model`, commit `3a2cdfd` (unchanged from GP v2).

**Analysts.** GP v2 as frozen in `tpcds-gp-prereg.md`: the same per-profile models, length models, target depths, realisation (`--process-infeasible skip`, `process_sim.STEP_CAP`) and input files. The SHA-256 hashes listed there were rechecked for this draft and are unchanged.

**The rationality dial β** (`process_sim.ProcessAnalyst`, `--process-rationality`):
- At each step the model still draws the mode and the action type (add, drop, view, group, backtrack, stop, ...).
- In GP v2 a directed session then drew a progress label (closer, same, farther) from the model and took a concrete move of that type in that class.
- With β set, a directed session ignores the label. Among all feasible concrete moves of the drawn type, it takes one with probability proportional to exp(−β·Δ), where Δ is the move's change in distance to the target.
  - **β = 0:** moves are uniform at random. Only the arrival stop knows the target.
  - **β = ∞:** the move that gets closest, uniform among ties.
  - **β = 3.87:** the β̂ fitted for the reported G1 runs.
- Undirected sessions are unchanged. Without the flag the analyst is GP v2's, byte for byte. Two dev cells rerun without it reproduce `gp-v2-dev2` exactly.
- One difference beyond the label: the label-following choice samples 200 moves when there are more, while the dial weighs all of them, so β = ∞ is truly greedy.

**Grid:**
- **Profiles:** REACT-IDA, SQLShare, RDA, ESW and trivago, all primary. Trivago is reported in full (decision 2026-11-23).
- **β:** 0, 1, 3.87, ∞. GP v2's label-following analyst (written "label") also runs as a reference, with no verdict.
- **Arms:**
  - shallow-2: start empty, two predicates to go;
  - shallow-1: start inside the plant's context, one predicate to go.
- **Directed share:** 0.5 only.

**Methods:** `goal_recog`, `insight_global`, `insight_generic`, `attention_belief`, `predicate_relax`, `current`, `random`.

## Scoring (`tpcds_destinations.gp_eval`)

These are the same as GP v2:
- directed hit@5 over prefixes with at least one observed step and at least two before the end (arrival, or the last step);
- differences paired by session, with a session bootstrap (2,000 resamples, seed 0).

The new statistic is for trends over β. Let d(β) = `goal_recog` − reference, the mean paired difference in a β cell.
- **`beta_contrast`:** d(∞) − d(0).
- **`beta_slope`:** the least-squares slope of d over the ranks of β (0, 1, 2, 3 for 0, 1, 3.87, ∞).
- Cells hold different sessions, so the bootstrap resamples sessions within each cell independently.

A directional rule passes when the point estimate meets the threshold and the 95% interval's lower bound is above 0.

## Dev evidence (seeds 0–9)

**Run:**
- `tpcds-destinations/artifacts/gp-beta-dev1/` (`run_all.sh`, `run_generate.sh`, `run_analysis.sh`; analysis in `analysis/cells.csv` and `analysis/grounding.csv`).
- 30 sessions per block, the same as `gp-v2-dev2`, so 300 sessions per cell and 12,600 sessions over 42 cells. That is the 40 β cells plus the two label cells.
- The label rows below are `gp-v2-dev2`'s share-0.5 cells.
- **Runtime:** 5,305 s with two cells at a time at 24 workers each, on the server under other load (load average 50–90).
- **Other dev runs seen before this draft:** the unit tests (seed 999), and nothing else with the dial.

**Two to go (shallow-2), hit@5 of directed sessions.** n is the number of scored sessions; "arrived" is the share of directed sessions that arrive.

| profile | β | n | arrived | `goal_recog` | `insight_global` | `attention_belief` | `goal_recog` − `insight_global` [95% CI] |
|---|---|---|---|---|---|---|---|
| ESW | 0 | 161 | .000 | .001 | .068 | .000 | −.067 [−.111, −.030] |
| ESW | 1 | 161 | .000 | .020 | .068 | .011 | −.048 [−.092, −.006] |
| ESW | 3.87 | 161 | .410 | .460 | .068 | .200 | +.392 [+.330, +.453] |
| ESW | ∞ | 161 | .478 | .515 | .068 | .225 | +.447 [+.390, +.507] |
| ESW | label | 161 | .081 | .239 | .068 | .065 | +.170 [+.108, +.232] |
| REACT-IDA | 0 | 116 | .000 | .009 | .069 | .000 | −.060 [−.103, −.017] |
| REACT-IDA | 1 | 116 | .000 | .011 | .069 | .001 | −.057 [−.103, −.017] |
| REACT-IDA | 3.87 | 114 | .143 | .177 | .070 | .133 | +.107 [+.039, +.176] |
| REACT-IDA | ∞ | 108 | .124 | .279 | .074 | .158 | +.205 [+.134, +.281] |
| REACT-IDA | label | 111 | .019 | .085 | .063 | .072 | +.022 [−.043, +.091] |
| SQLShare | 0 | 68 | .000 | .017 | .044 | .000 | −.027 [−.068, +.000] |
| SQLShare | 1 | 68 | .000 | .027 | .044 | .012 | −.017 [−.064, +.020] |
| SQLShare | 3.87 | 68 | .025 | .150 | .044 | .133 | +.106 [+.020, +.196] |
| SQLShare | ∞ | 68 | .043 | .211 | .044 | .148 | +.167 [+.070, +.268] |
| SQLShare | label | 68 | .006 | .113 | .044 | .071 | +.069 [+.000, +.140] |
| RDA | 0 | 102 | .000 | .005 | .049 | .000 | −.044 [−.088, −.010] |
| RDA | 1 | 107 | .000 | .005 | .056 | .000 | −.051 [−.093, −.014] |
| RDA | 3.87 | 104 | .019 | .074 | .058 | .059 | +.017 [−.043, +.075] |
| RDA | ∞ | 105 | .025 | .122 | .057 | .087 | +.064 [−.002, +.131] |
| RDA | label | 104 | .019 | .050 | .048 | .040 | +.002 [−.056, +.055] |
| trivago | 0 | 110 | .000 | .000 | .073 | .000 | −.073 [−.127, −.027] |
| trivago | 1 | 110 | .000 | .002 | .073 | .002 | −.071 [−.125, −.025] |
| trivago | 3.87 | 110 | .025 | .104 | .073 | .065 | +.032 [−.039, +.100] |
| trivago | ∞ | 110 | .019 | .096 | .073 | .087 | +.023 [−.043, +.090] |
| trivago | label | 109 | .000 | .095 | .073 | .075 | +.021 [−.051, +.095] |

**One to go (shallow-1).**

| profile | β | n | arrived | `goal_recog` | `insight_global` | `attention_belief` | − `insight_global` [95% CI] | − `attention_belief` [95% CI] |
|---|---|---|---|---|---|---|---|---|
| ESW | 0 | 161 | .000 | .131 | .068 | .099 | +.063 [+.010, +.115] | +.032 [+.003, +.065] |
| ESW | 1 | 161 | .006 | .186 | .068 | .140 | +.118 [+.059, +.174] | +.046 [+.009, +.087] |
| ESW | 3.87 | 147 | .509 | .643 | .061 | .314 | +.581 [+.513, +.649] | +.328 [+.271, +.386] |
| ESW | ∞ | 146 | .578 | .822 | .062 | .356 | +.760 [+.704, +.816] | +.466 [+.410, +.517] |
| ESW | label | 158 | .180 | .370 | .070 | .190 | +.300 [+.231, +.369] | +.179 [+.130, +.228] |
| REACT-IDA | 0 | 110 | .000 | .453 | .073 | .798 | +.381 [+.277, +.483] | −.345 [−.423, −.269] |
| REACT-IDA | 1 | 108 | .000 | .442 | .074 | .826 | +.368 [+.266, +.471] | −.385 [−.455, −.308] |
| REACT-IDA | 3.87 | 91 | .348 | .549 | .066 | .963 | +.483 [+.371, +.597] | −.414 [−.502, −.327] |
| REACT-IDA | ∞ | 84 | .429 | .938 | .048 | .992 | +.891 [+.815, +.954] | −.054 [−.101, −.016] |
| REACT-IDA | label | 93 | .211 | .491 | .075 | .910 | +.416 [+.305, +.525] | −.419 [−.513, −.326] |
| SQLShare | 0 | 68 | .000 | .488 | .044 | .414 | +.444 [+.327, +.556] | +.074 [+.018, +.137] |
| SQLShare | 1 | 68 | .006 | .518 | .044 | .443 | +.474 [+.354, +.587] | +.075 [+.010, +.146] |
| SQLShare | 3.87 | 62 | .112 | .655 | .048 | .532 | +.607 [+.494, +.716] | +.124 [+.049, +.205] |
| SQLShare | ∞ | 59 | .137 | .724 | .051 | .596 | +.673 [+.563, +.776] | +.128 [+.051, +.209] |
| SQLShare | label | 65 | .062 | .537 | .046 | .491 | +.490 [+.365, +.612] | +.046 [−.004, +.101] |
| RDA | 0 | 91 | .000 | .254 | .099 | .103 | +.155 [+.055, +.258] | +.151 [+.082, +.226] |
| RDA | 1 | 93 | .006 | .242 | .097 | .133 | +.145 [+.041, +.245] | +.109 [+.042, +.181] |
| RDA | 3.87 | 81 | .186 | .513 | .099 | .299 | +.414 [+.276, +.541] | +.214 [+.121, +.310] |
| RDA | ∞ | 76 | .193 | .524 | .105 | .410 | +.419 [+.286, +.547] | +.114 [+.052, +.185] |
| RDA | label | 84 | .106 | .421 | .095 | .350 | +.325 [+.204, +.440] | +.070 [+.009, +.131] |
| trivago | 0 | 107 | .000 | .559 | .065 | .332 | +.493 [+.408, +.580] | +.227 [+.155, +.307] |
| trivago | 1 | 106 | .006 | .559 | .066 | .333 | +.493 [+.401, +.583] | +.226 [+.152, +.307] |
| trivago | 3.87 | 100 | .106 | .626 | .070 | .384 | +.556 [+.456, +.645] | +.242 [+.158, +.321] |
| trivago | ∞ | 99 | .124 | .553 | .091 | .377 | +.462 [+.354, +.565] | +.176 [+.112, +.249] |
| trivago | label | 106 | .056 | .471 | .085 | .332 | +.386 [+.284, +.484] | +.139 [+.080, +.208] |

**Trend over β, two to go, `goal_recog` − `insight_global`:**

| profile | `beta_contrast` (∞ − 0) [95% CI] | `beta_slope` per rank [95% CI] |
|---|---|---|
| ESW | +.514 [+.444, +.589] | +.198 [+.176, +.222] |
| REACT-IDA | +.265 [+.180, +.348] | +.096 [+.069, +.122] |
| SQLShare | +.193 [+.086, +.299] | +.070 [+.037, +.103] |
| RDA | +.109 [+.033, +.185] | +.039 [+.015, +.063] |
| trivago | +.096 [+.013, +.177] | +.039 [+.012, +.065] |

**Trend over β, one to go, `goal_recog` − `attention_belief`:**

| profile | ∞ − 0 [95% CI] |
|---|---|
| ESW | +.434 [+.373, +.496] |
| REACT-IDA | +.291 [+.200, +.380] |
| SQLShare | +.054 [−.040, +.154] |
| RDA | −.037 [−.138, +.062] |
| trivago | −.051 [−.155, +.046] |

**What dev shows:**
- **Two to go, the dial does what it should.**
  - At β = 0, `goal_recog` is below history-free mining in every profile: −.03 to −.07, with every upper bound at or below 0. β = 1 is about the same (−.02 to −.07).
  - At β ≥ 3.87 it is ahead, with a lower bound above 0, under ESW, REACT-IDA and SQLShare. Under RDA and trivago it is ahead only in point estimate (+.02 to +.06). Those two have the lowest arrival rates (≤ .025 at β = ∞).
  - GP v2's label-following analyst sits between β = 1 and β = 3.87 in every profile.
- **Random moves hurt the recogniser at two to go:** its hit@5 is about 0 at β = 0, below `insight_global`'s base rate. Random predicates draw it away from the mined insights.
- **One to go, `goal_recog` is ahead even at β = 0.**
  - It leads `insight_global` by .06–.49 and `attention_belief` by .03–.23 in every profile except REACT-IDA.
  - The start state is the plant's context, so the prefix already carries the destination's first predicate whatever the analyst does next.
  - The shallow-1 arm therefore does not isolate purposeful movement, and only shallow-2 carries a β hypothesis.
- **At one to go, the local heuristic gains from rational moves too.** Under RDA and trivago, `attention_belief` rises with β as fast as `goal_recog`, so their difference does not grow.
- **The dial controls moves, not actions.** Even at β = ∞, arrival at two to go is .02–.04 under RDA, SQLShare and trivago, against .48 under ESW. The fitted models spend most steps viewing, grouping, backtracking or stopping, and a session ends when the model stops.

**Drift against the real log** (generated sessions, share 0.5, 1,000 per profile, arm and β; `analysis/grounding.csv`):
- **Undirected sessions** are identical across β by construction (the same length KS and mix TV in every β run). They match GP v2 dev2: length KS .024–.117 and mix TV .023–.215.
- **Directed sessions** change with β, because arrival ends them early. Length KS against the whole real log, β = 0 → ∞:

  | | ESW | REACT-IDA | SQLShare | RDA | trivago |
  |---|---|---|---|---|---|
  | shallow-2 | .102 → .321 | .113 → .094 | .060 → .064 | .083 → .121 | .066 → .088 |
  | shallow-1 | .102 → .399 | .158 → .227 | .060 → .097 | .125 → .242 | .076 → .147 |

  Mix TV, β = 0 → ∞:

  | | ESW | REACT-IDA | SQLShare | RDA | trivago |
  |---|---|---|---|---|---|
  | shallow-2 | .115 → .126 | .056 → .134 | .202 → .319 | .105 → .194 | .052 → .038 |
  | shallow-1 | .115 → .129 | .047 → .051 | .135 → .225 | .100 → .156 | .035 → .047 |

  The real log mixes directed and undirected sessions, so these are descriptive. At high β, ESW's directed sessions are much shorter than its log's (median 24 against 38.5 at two to go). High-β behaviour is the counterfactual this design asks about; it is not a fit to the log.

## Held-out protocol (run once)

**Databases.** Fresh seeds 190–199, which no earlier pre-registration used (they used 100–189): shallow databases built and mined, with no method run on them.

**Run:**

```sh
# from the tpcds-destinations process-model worktree, at commit c41c9b3, with this file frozen and committed
PREREG=tpcds-beta-prereg.md \
  artifacts/gp-beta-dev1/run_heldout.sh
```

- **Environment:** `PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, set by the script; 48 workers per cell.
- **Cells:** 5 profiles × 2 arms × β ∈ {∞, 0, 3.87, 1, label}, share 0.5, 60 sessions per block, so 600 sessions per cell and 30,000 in all.
  - Each cell runs `artifacts/gp-beta-dev1/run_cell.sh OUT PROFILE ARM 0.5 60 BETA 190 … 199`;
  - that is `tpcds_destinations.run --families GP --sharing unique --process-share 0.5 --process-n 60 --process-infeasible skip --process-max-steps STEP_CAP[profile] --process-rationality BETA` (none for label), with the GP v2 fits and depths.
- **Generated-only:** 1,000 sessions per profile, arm and numeric β, for arrival and drift.
- **Analysis:** `tpcds_destinations.gp_eval` over all cells, into `artifacts/gp-beta-heldout1/analysis/`.
- **Guards:**
  - `run.py` and `process_sim generate` refuse seeds 100+ without `--prereg`;
  - the script refuses a pre-registration without a `**Frozen` line.

**Power.** Held-out cells have twice dev's sessions, so the SEs are dev's divided by √2. The session bootstrap does not capture variation between seed sets. SQLShare's GP v2 dev gain (+.064) vanished on held-out (+.001), so the thresholds below sit about two held-out SEs below the dev effects, not one.

| Rule | Dev effect | Dev SE | Held-out SE | Threshold | Power (threshold met and lower bound > 0) |
|---|---|---|---|---|---|
| H5a ESW | +.514 | .037 | .026 | +.40 | > .99 |
| H5b REACT-IDA | +.265 | .043 | .030 | +.18 | > .99 |
| H5c SQLShare | +.193 | .054 | .038 | +.12 | about .97 |
| H5d RDA | +.109 | .039 | .028 | +.06 | about .96 |
| H5e trivago | +.096 | .042 | .030 | +.05 | about .90 |

**Runtime estimate.** Dev took 5,305 s for 12,600 sessions at 2 × 24 workers on a loaded host. Held-out has 30,000 sessions, plus building and mining 10 databases (about 5 minutes each, in parallel) and the generated runs (about 15 minutes). GP v2's held-out took 3 h 9 min for 18,000 sessions at 48 workers. Estimate 4–5 hours with 48 workers on the server, depending on its load.

## Hypotheses

Hit@5 of directed sessions at share 0.5, two to go (shallow-2), per profile.

| # | Rule | Dev | Expectation |
|---|---|---|---|
| H5a | ESW: `beta_contrast` of `goal_recog` − `insight_global` ≥ +0.40 | +.514 | pass |
| H5b | REACT-IDA: the same ≥ +0.18 | +.265 | pass |
| H5c | SQLShare: the same ≥ +0.12 | +.193 | pass |
| H5d | RDA: the same ≥ +0.06 | +.109 | pass |
| H5e | trivago: the same ≥ +0.05 | +.096 | pass, the weakest |
| H6 | Every profile, β = 0: `goal_recog` − `insight_global` ≤ +0.02, with 95% upper bound ≤ +0.05 | −.027 to −.073; upper bounds ≤ .000 | pass in all five |

**H5 as a whole** ("the advantage grows with β in every profile") holds when H5a–e all pass. `beta_slope` is reported beside each contrast as a secondary check of the same direction. Dev slopes are +.039 to +.198, each with a lower bound above 0.

**H6 is a sanity check.** If the recogniser beat history-free mining when moves ignore the target, its advantage would come from something other than the trajectory's direction, such as the start state, the action mix or the plant layout.

**Descriptive (no verdict):**
- **D1, crossover β\*:** per profile and arm, the smallest β in {0, 1, 3.87, ∞} at which `goal_recog` − reference has a 95% lower bound above 0. References are `insight_global` at both arms and `attention_belief` at one to go.

  Dev values:

  | | ESW | REACT-IDA | SQLShare | RDA | trivago |
  |---|---|---|---|---|---|
  | two to go, vs `insight_global` | 3.87 | 3.87 | 3.87 | none (∞: lower bound −.002) | none |
  | one to go, vs `insight_global` | 0 | 0 | 0 | 0 | 0 |
  | one to go, vs `attention_belief` | 0 | none (∞: −.054) | 0 | 0 | 0 |

  Where no β qualifies, the profile is reported as "none". Where every β qualifies, β\* = 0, which means the arm's start state already gives the destination away.
- **D2:** one to go, `beta_contrast` of `goal_recog` − `attention_belief` per profile. Dev: ESW +.434, REACT-IDA +.291, SQLShare +.054, RDA −.037, trivago −.051.
- **D3:** the label-following (GP v2) cells beside the β cells: where the fitted behaviour sits on the dial. Dev: between β = 1 and 3.87 at two to go in every profile.
- **D4:** arrival rates per profile, arm and β.
- **D5:** drift of directed and undirected generated sessions per β, as in the dev section.
- **D6:** separation AUROC and false destinations per cell, as in GP v2 (undirected sessions do not depend on β).

## What a result would mean

- **H5a–e and H6 pass:** the recogniser's advantage over history-free mining at two predicates to go is caused by the analyst moving toward its destination.
  - It is absent when moves are random and grows as they become purposeful, under every fitted action process.
  - Which profiles show a gain in GP v2 then reads as a statement about how purposeful their moves are, not about the method.
- **H6 fails:** something other than direction gives `goal_recog` an edge at two to go, and H5 cannot be read causally.
- **H5d–e fail with H5a–c passing:** under RDA and trivago action processes, even greedy moves rarely reach or approach a two-predicate destination within the fitted session lengths (dev arrival ≤ .025). The dial cannot overcome an action mix dominated by looking.
- **One to go is not tested on β.** The start state already carries the destination's first predicate, and `goal_recog`'s lead there at β = 0 (D1) says so.

## Known caveats, decided before the held-out run

- **The dial changes the move, not the action type, the length model or the stop.** Arrival at β = ∞ is far below 1 in most profiles. A fully rational analyst would also choose purposeful action types, which is not modelled here.
- **β is on the scale of distance steps** (each predicate is 1, and a grouping on the target's field is 0.5). β = 3.87 is G1's β̂ and not a fit to any log.
- **At high β, directed sessions drift from the log's lengths,** most for ESW (length KS up to .40). The dial is a counterfactual on behaviour.
- **β = ∞ weighs every feasible move, while the label-following choice samples 200.** This only matters for comparing "label" with the β cells (D3).
- **No further dev tuning** after the `gp-beta-dev1` grid.
