# Other sessions' endpoints in the profile experiment: pre-registration

**Frozen 2026-12-23, before any held-out run.** Code: `tpcds-destinations` commit `8fa8aca` on branch `peers`. Checked at the freeze: the dev table below was recomputed from the stored points by a separate script and agrees in every cell; `src/` differs from `dials` `7a1f570` only by the new method and its registry entry; no database exists for seeds 240–249.

This qualifies the profile experiment: `tpcds-gp-prereg.md` (frozen 2026-11-16) and `tpcds-gp-results.md` (held-out seeds 180–189; H1a, H2a and H2b passed).

**The question.** In that experiment `goal_recog` receives, among its candidates, the endpoints of the other 59 sessions on the database. Two sessions can pursue the same goal, so the endpoint of one that arrived can hand the goal to the other. The registered leads combine what `goal_recog` reads from the session itself with what it takes from other sessions, and the paper did not separate the two. This run turns the endpoints off for `goal_recog` and asks:

- Do the three registered leads that passed hold without the endpoints?
- What do the endpoints add to `goal_recog`'s hit rate?
- On sessions without a goal, how much of `goal_recog`'s low false-destination rate comes from the endpoints?

## The benchmark

**Code:**
- `tpcds-destinations`, branch `peers` (from `dials` at `7a1f570`), commit `8fa8aca`. `src/` and `tests/` are those of `2bbb9ed`, the commit the dev run used. The generator, `goal_recog`, the miners, `attention_belief` and the scoring are unchanged from `dials`: one dev cell run from both sources gives identical points for the four existing methods, the likelihood-evaluation count included. The branch adds `goal_recog_nopeers`, three tests and the scripts in `artifacts/peers-dev1/`. 73 tests pass with `PYTHONHASHSEED=0`.
- `query-data-predictor`, branch `process-model`, commit `3a2cdfd`.

**Data, analysts and grid:** the profile experiment's, as its held-out run had them (`artifacts/peers-dev1/run_cell.sh`).
- SF1 shallow databases, 24 two-predicate plants each.
- The frozen per-source fits of ESW, SQLShare, RDA, trivago and REACT-IDA; moves follow the progress label (no β); infeasible actions skipped; each profile's step cap.
- Arms: two to go (`shallow-2`, sessions start empty) and one to go (`shallow-1`, sessions start inside a plant's context).
- Goal shares 0.25, 0.5 and 0.75; 60 sessions per database, so 600 per cell and 18,000 in all.
- Sessions with a goal take the database's plants in order. With more than 24 such sessions on a database, goals repeat: at share 0.5 about 30 sessions pursue 24 plants, at 0.75 about 45 do.

**Methods (five):**
- `goal_recog` (β̂ = 3.87), `insight_global`, `attention_belief`, `crowd`: unchanged.
- **`goal_recog_nopeers`** (`recognition.py`): `goal_recog` with other sessions' endpoints left out of its candidates. The candidates are the refinements of the last five visited states and the plain miner's top 100, as before; the prior is uniform, β is 3.87 and the ranking is the same. On a session with no peers it returns `goal_recog`'s list (`tests/test_peers.py`).

On the same sessions, (`goal_recog` − ref) − (`goal_recog_nopeers` − ref) = `goal_recog` − `goal_recog_nopeers`. That one paired difference is what the endpoints add to every lead.

## Scoring

As in the profile experiment (`gp_eval`):
- **Sessions with a goal** are scored against it whether they arrive or not. A session's score is its mean hit@5 (row Jaccard ≥ 0.5) over prefixes with at least one observed step and at least two steps before its end (arrival, or its last step). Sessions with no such prefix are left out.
- **Sessions without a goal:** the false-destination rate is the mean, over prefixes with at least one observed step, of "a top-five candidate matches some plant".
- **Differences** are paired by session, with the session bootstrap of `gp_eval.paired` (2,000 resamples, seed 0) for the 95% interval. A seed-level bootstrap (the ten databases resampled) and the count of seeds with a positive and a negative mean are reported with every difference.
- **The primary analysis pools the three goal shares** within a profile and arm, as the profile experiment did. Per-share results are descriptive.
- `artifacts/peers-dev1/analyze.py` writes the tables and `verdicts.py` applies the rules below.

## Dev evidence (seeds 0–9)

**Run:** `tpcds-destinations/artifacts/peers-dev1/` (`summary.md`), the grid above, code `2bbb9ed`, 18,000 sessions, no failure and no method timeout. Four cells' pooled values were recomputed from the points without `gp_eval` and agree.

**Other results seen before this draft:** the profile experiment's dev and held-out runs, and every later run of this project.

**hit@5 on sessions with a goal, shares pooled:**

| Profile | Arm | n | `goal_recog` | no peers | `crowd` | `insight_global` | `attention_belief` | `goal_recog` − no peers [95% CI] | seeds +/− |
|---|---|---|---|---|---|---|---|---|---|
| ESW | two to go | 953 | .225 | .234 | .005 | .085 | .069 | −.008 [−.014, −.003] | 2/8 |
| ESW | one to go | 924 | .346 | .391 | .015 | .084 | .169 | −.045 [−.053, −.037] | 0/10 |
| SQLShare | two to go | 402 | .091 | .115 | .005 | .052 | .060 | −.024 [−.040, −.011] | 0/7 |
| SQLShare | one to go | 381 | .519 | .568 | .010 | .055 | .476 | −.049 [−.071, −.029] | 0/10 |
| RDA | two to go | 585 | .062 | .079 | .003 | .087 | .047 | −.016 [−.029, −.004] | 0/6 |
| RDA | one to go | 512 | .478 | .505 | .002 | .104 | .358 | −.026 [−.041, −.013] | 0/8 |
| trivago | two to go | 611 | .059 | .078 | .003 | .093 | .047 | −.018 [−.029, −.009] | 1/8 |
| trivago | one to go | 571 | .494 | .508 | .011 | .100 | .349 | −.014 [−.023, −.006] | 1/9 |
| REACT-IDA | two to go | 653 | .087 | .094 | .009 | .080 | .056 | −.007 [−.017, +.003] | 2/5 |
| REACT-IDA | one to go | 550 | .479 | .621 | .031 | .089 | .860 | −.142 [−.168, −.115] | 0/10 |

**The endpoints lower `goal_recog`'s hit rate in all ten cells**, with the interval below 0 in nine.

**The profile experiment's leads** (two to go against `insight_global`, one to go against `attention_belief`), with the threshold each had there:

| Profile | Arm | Threshold | Held-out 180–189, `goal_recog` | Dev, `goal_recog` | Dev, no peers |
|---|---|---|---|---|---|
| ESW | two to go | +.12 | +.125 [+.099, +.151] pass | +.140 [+.115, +.166] | +.149 [+.125, +.173] |
| ESW | one to go | +.15 | +.195 [+.174, +.215] pass | +.177 [+.158, +.199] | +.222 [+.202, +.243] |
| RDA | one to go | +.10 | +.124 [+.096, +.151] pass | +.120 [+.093, +.148] | +.146 [+.117, +.175] |
| trivago | one to go | +.13 | +.117 [+.090, +.148] fail | +.145 [+.117, +.173] | +.159 [+.131, +.188] |
| SQLShare | two to go | +.04 | +.001 [−.030, +.035] fail | +.039 [+.005, +.070] | +.063 [+.033, +.093] |
| SQLShare | one to go | +.03 | +.030 [−.001, +.062] fail | +.043 [+.013, +.073] | +.093 [+.061, +.126] |

**Why the endpoints do not help.** A scored session's goal is also another session's in 61–64% of cases, but that other session arrived in only 0.3–10% (arrival is rare under the fitted profiles). Where it did, the endpoints help at two to go (ESW: +.090 on 48 sessions). Everywhere else they are 11–54 extra candidates that are not the goal (ESW two to go: −.014 on 905 sessions). The difference is negative at goal share 0.25 too, where almost no goal is shared. The pool holds a match for the goal at .479 of scored prefixes with the endpoints and .440 without (ESW, two to go).

**Sessions without a goal, two to go, shares pooled** (false-destination rate):

| Profile | n | `goal_recog` | no peers | `insight_global` | `goal_recog` − no peers [95% CI] | no peers − `insight_global` [95% CI] |
|---|---|---|---|---|---|---|
| ESW | 847 | .124 | .175 | .910 | −.050 [−.062, −.039] | −.736 [−.758, −.712] |
| SQLShare | 556 | .176 | .633 | .912 | −.457 [−.493, −.420] | −.279 [−.315, −.244] |
| RDA | 846 | .042 | .090 | .910 | −.048 [−.062, −.035] | −.820 [−.845, −.794] |
| trivago | 839 | .061 | .354 | .909 | −.293 [−.320, −.266] | −.556 [−.587, −.525] |
| REACT-IDA | 845 | .262 | .553 | .911 | −.290 [−.319, −.263] | −.358 [−.391, −.325] |

**The endpoints lower the false-destination rate at two to go.** When no observed action tells the candidates apart, the posterior is flat and the top five follows the pool's order, in which the endpoints come before the miner's list. The endpoints are mostly not plants; the miner's top insights are. Under SQLShare at share 0.5 the posterior is flat at 35% of these prefixes, and there the rate is .23 with the endpoints and .94 without. At one to go the two rates are within .02 of each other in every profile.

**Separation** (AUROC of the top score between sessions with and without a goal) moves by at most .03 either way.

## Held-out protocol (run once)

**Databases.** Fresh seeds 240–249. No earlier pre-registration used them, no database has been built for them, and no method has run on them. (Seeds 210–219 stay reserved for another run.)

**Run:**

```sh
# from the tpcds-destinations peers worktree, with this file frozen and committed
PREREG=tpcds-peers-prereg.md \
  STREAMS=2 WORKERS=24 artifacts/peers-dev1/run_heldout.sh
```

- **Environment:** `PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, set by `env.sh`.
- **Databases first, one at a time:** `artifacts/dials-profiles-dev1/build_dbs.py` builds and mines the ten shallow databases in one process. No cell starts until it returns.
- **Cells:** the 30 of `jobs.sh`, 600 sessions each, by `run_cell.sh`, two at a time with 24 workers each.
- **Analysis:** `analyze.py` into `artifacts/peers-heldout1/analysis/`, then `verdicts.py` into `analysis/verdicts.md`, only if all 30 cells wrote their points.
- **Guards:**
  - `run.py` and `build_dbs.py` refuse seeds 100+ without a pre-registration;
  - the script refuses a pre-registration without a `**Frozen` line, a line that names no commit, a commit that is not the worktree's HEAD or an ancestor of it, and any difference in `src/` or the run scripts between that commit, HEAD and the working tree;
  - the script refuses to run when `artifacts/peers-heldout1/` exists. `RESUME=1` continues an interrupted run (finished cells are kept) and still refuses once an analysis exists. A resume is a deviation and is reported as one.
- **Tested:** with `TEST=1` the script ran all three stages on dev seeds 0 and 1 (12 sessions per database, a scratch output directory, 30 cells, 16 minutes). Each guard above was seen to refuse. The test mode's seeds are fixed in the script and it cannot reach a held-out seed.

**Thresholds:**
- P1–P3 keep the profile experiment's thresholds (H1a, H2a, H2b) and its rule form, so that the same rule is read with and without the endpoints.
- P4's margin is 0.02, the smallest difference any rule of this project treats as an effect (the controls' C2 and C7). It is not computed from the dev values, but it was chosen while partial dev results for ESW were visible.
- P5 and P7 take half the dev difference, rounded towards zero to two decimals. P7 uses one threshold for five profiles: half of the smallest dev difference (−.048).
- P6 takes the dev count less two.
- P8 keeps H4's threshold (−0.20).

**Power.** Held-out has as many sessions as dev, so held-out SEs equal dev's (the session-bootstrap interval's width over 3.92). Power is the chance of a pass if the held-out effect equals dev's.

| Rule | Dev | SE | Threshold | Power |
|---|---|---|---|---|
| P1 ESW, two to go: no peers − `insight_global` | +.149 | .012 | ≥ +.12 | about .99 at the dev effect; about .86 if the effect is the profile experiment's held-out lead plus the dev gap (+.133) (flagged) |
| P2 ESW, one to go: no peers − `attention_belief` | +.222 | .011 | ≥ +.15 | > .99 |
| P3 RDA, one to go: no peers − `attention_belief` | +.146 | .015 | ≥ +.10 | > .99 |
| P4 the endpoints add less than .02, three cells | upper bounds −.003, −.037, −.013 | .003–.007 | upper bound < +.02 | > .99 |
| P5 ESW, one to go: `goal_recog` − no peers | −.045 | .004 | ≤ −.02 | > .99 |
| P6 cells with the interval below 0 | 9 of 10 | | ≥ 7 | about .98 if the cells are independent (per-cell power at the dev effects: .28 REACT-IDA two to go, .71 RDA two to go, .86–.96 for five cells, > .99 for three) |
| P7 no goal, two to go: `goal_recog` − no peers, five profiles | −.048 to −.457 | .006–.019 | ≤ −.02 | > .99 |
| P8 no goal, two to go: no peers − `insight_global`, five profiles | −.279 to −.820 | .012–.018 | ≤ −.20 | > .99 by the session SE; SQLShare's seed-level interval is [−.344, −.187], so about .97 at the seed level (flagged) |

The session bootstrap does not capture variation between seed sets. The profile experiment showed how large that can be: ESW's two-to-go lead was +.159 on its dev seeds and +.125 on held-out, and SQLShare's two leads did not replicate.

**Runtime estimate.** Building and mining ten shallow databases one at a time took 37 minutes for seeds 220–229. The dev cells took 72 minutes at two streams of 24 workers, with a test using 12 more cores for 16 of them. The analysis takes about two minutes. Estimate 1 hour 45 minutes to 2 hours on an idle server.

## Hypotheses

Seeds 240–249, shares pooled. Each rule gets its own verdict. A rule with several cells passes when every cell does.

| # | Rule | Dev | Expectation |
|---|---|---|---|
| P1 | ESW, two to go: `goal_recog_nopeers` − `insight_global` ≥ +0.12 with the lower bound above 0 (H1a without the endpoints) | +.149 [+.125, +.173] | pass, uncertain (the same rule with the endpoints passed at +.125 on seeds 180–189) |
| P2 | ESW, one to go: `goal_recog_nopeers` − `attention_belief` ≥ +0.15 with the lower bound above 0 (H2a without the endpoints) | +.222 [+.202, +.243] | pass |
| P3 | RDA, one to go: `goal_recog_nopeers` − `attention_belief` ≥ +0.10 with the lower bound above 0 (H2b without the endpoints) | +.146 [+.117, +.175] | pass |
| P4 | In each of the three cells of P1–P3, the 95% upper bound of `goal_recog` − `goal_recog_nopeers` is below +0.02 (the endpoints add less than 0.02 to the lead) | upper bounds −.003, −.037, −.013 | pass |
| P5 | ESW, one to go: `goal_recog` − `goal_recog_nopeers` ≤ −0.02 with the upper bound below 0 (the endpoints lower the hit rate) | −.045 [−.053, −.037], ten of ten seeds | pass |
| P6 | The 95% interval of `goal_recog` − `goal_recog_nopeers` lies below 0 in at least seven of the ten profile × arm cells (the endpoints lower the hit rate across profiles) | nine of ten | pass |
| P7 | Sessions without a goal, two to go, each of the five profiles: false-destination rate of `goal_recog` − `goal_recog_nopeers` ≤ −0.02 with the upper bound below 0 (the endpoints lower the false-destination rate) | −.050, −.457, −.048, −.293, −.290 | pass |
| P8 | Sessions without a goal, two to go, each of the five profiles: false-destination rate of `goal_recog_nopeers` − `insight_global` ≤ −0.20 with the upper bound below 0 (H4's threshold without the endpoints, shares pooled) | −.736, −.279, −.820, −.556, −.358 | pass; SQLShare is the cell that could fail |

**Composite readings:**
- **"The registered leads do not come from other sessions' endpoints"** holds when P1, P2, P3 and P4 pass. If P4 passes and one of P1–P3 fails while `goal_recog`'s own lead on the same sessions also misses that threshold, the failure is the seeds' and the reading still holds for the cells that passed; the paper says which.
- **"The endpoints cost `goal_recog` hits"** holds when P5 and P6 pass.
- **"Part of `goal_recog`'s low false-destination rate comes from the endpoints, and it stays below mining's without them"** holds when P7 and P8 pass.

**Descriptive (no verdict):**
- **D1:** hit@5 of all five methods per profile and arm, pooled and per share, with session and seed-level intervals and per-seed values.
- **D2:** `goal_recog`'s own leads on the same sessions against the profile experiment's thresholds (the companion table in `verdicts.md`), including trivago's and SQLShare's.
- **D3:** the share of scored sessions whose goal another session pursues, the share where that session arrived, and `goal_recog` − `goal_recog_nopeers` within each group.
- **D4:** pool size and the share of scored prefixes whose pool holds a match for the goal, with and without the endpoints.
- **D5:** `crowd`'s hit rate.
- **D6:** false-destination rates at one to go and per share, and `goal_recog_nopeers` − `insight_global` per share (H4 was per share).
- **D7:** separation AUROC with and without the endpoints.
- **D8:** cost per prefix and any method timeout or failure.

## What a result would mean

- **P1–P4 pass:** the paper can say that the leads of the profile experiment are `goal_recog`'s reading of the session itself. It replaces "we did not separate that contribution" with the size: removing the endpoints changes each lead by the reported amount, and not in `goal_recog`'s favour.
- **P4 fails in a cell:** the endpoints may add 0.02 or more there, and the paper reports that lead without the endpoints.
- **P1, P2 or P3 fails while P4 passes:** read D2. If `goal_recog`'s own lead misses the threshold on these seeds too, the lead did not replicate on a third set of seeds, with or without the endpoints, and the paper reports that. If `goal_recog`'s own lead meets it and the lead without the endpoints does not, P4 cannot have passed in that cell.
- **P5 and P6 pass:** the endpoints are distractors for `goal_recog` under these profiles. The paper says so in one sentence where it introduces what methods receive, and the hit rates of the profile, rationality and switching experiments are, if anything, understated for `goal_recog`.
- **P5 or P6 fails:** the cost seen on dev was noise, and the paper says only that the endpoints add nothing (if P4 passes).
- **P7 and P8 pass:** lesson 5's false-destination rates must be attributed correctly. `goal_recog` names few false destinations partly because, when the evidence does not separate its candidates, other sessions' endpoints fill its top five. Without them its rate is higher and still below mining's. The paper reports both rates.
- **P8 fails for a profile:** without the endpoints `goal_recog` is not shown to name fewer false destinations than mining there by the registered margin, and the paper's statement about false destinations is limited to the profiles that pass.
- **P7 fails:** the dev effect was noise, and lesson 5's sentence that the rate depends on other sessions' endpoints loses its support.

## Known caveats, decided before the held-out run

- **One experiment.** The endpoints are turned off in the profile experiment only. The rationality and switching experiments use the same generator and methods at fixed β and are not rerun. The goal-directed experiment and its controls give every session a different goal.
- **The endpoints enter by pool order as well as by content.** They come before the miner's list among `goal_recog`'s candidates, and ties keep that order. Removing them changes which candidates win ties. The run measures the two together and does not separate them.
- **Arrival is rare under the fitted profiles,** so few sessions have a peer whose endpoint is their goal. The result says little about a setting where most analysts arrive.
- **`crowd` is unchanged** and still receives the endpoints; it is their own baseline.
- **P1's power is uncertain** (see Power), and a failure of P1–P3 is read with D2.
- **P1–P3 and P8 reuse thresholds set for `goal_recog` with the endpoints.** They were not re-derived from this dev run.
- **Trivago and SQLShare leads** failed their thresholds in the profile experiment and get no rule here. They are in D2.
- **No further dev tuning** after `artifacts/peers-dev1`.

## Ground rules

- Everything is run once, by the command above.
- No method, analyst, parameter, slice or rule changes after this file is frozen and committed.
- Numbers are read from `artifacts/peers-heldout1/analysis/` (`tables.md`, `pairs.csv`, `false_dest.csv`, `sharing.csv`, `verdicts.md`).
- Every rule's verdict is reported, with the expectation stated here beside it.
- Any departure from this file is written in a dated "Deviations" section.
