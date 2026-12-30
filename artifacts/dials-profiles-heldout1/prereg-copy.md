# Behaviour dials on log-fitted analysts: pre-registration

**Frozen 2026-12-21, before any held-out run.** The protocol is the search-paper commit that made this line. After it, this file changes only by an appended, dated "Deviations" section. No database for seeds 220–229 had been built and no method had run on them when this line was written.

This extends `tpcds-dials-prereg.md` (frozen at `67d780c`) and its results, `tpcds-dials-results.md`. That study turned the behaviour dials on the literature base, a hand-specified analyst. This one turns two of them, goal switching and the stop rule, on two analysts whose action process is fitted to real logs: the frozen GP v2 profiles ESW and SQLShare.

**The question.** The literature base gave two findings. Goal switching removes `goal_recog`'s lead over history-free mining (H7a–b passed). The stopping rule does not change which method wins (H9 passed). Both were shown on one hand-specified action process. Do they hold when the action process is fitted to a log?

## The benchmark

**Code:**
- `tpcds-destinations`, branch `dials`, commit `b7d8150` (the generator and `gp_eval` are unchanged since `42176b4`, the commit the dials pre-registration froze; the commits after it add the dials held-out outputs, a running example, this run's scripts and its dev outputs);
- `query-data-predictor`, branch `process-model`, commit `3a2cdfd` (unchanged since GP v2).

**Inputs (SHA-256, rechecked for this draft; the same files and hashes as `tpcds-gp-prereg.md`):**
- `process-model-v2-length-lognormal/model-esw.json`: `94bbea77172a502577a3266f7e88a962bf215f4e97151f493c53289c378d934a`
- `process-model-v2-length-lognormal/model-sqlshare.json`: `b929a7cfc55306b52fd3905d9b7baad28e5ccbf762057e29e6889ddf1d7aa14c`
- `directed-v1/directed.json` (target depths, passed as in GP v2; the shallow-1 and shallow-2 arms do not read it): `f7b1693f0eb60dc97edf53e2cfc6fee4f0aaed1d43e755ad4b08538fe31a9b53`
- `exploration-logs-v2/steps.parquet` (the real steps the grounding check reads): `6e3cd98905f21bab4ce2b3bb9cff38f80d4f7225708e00392a50b4e48be9ab67`

**Analysts: the frozen GP v2 profiles ESW and SQLShare,** exactly as `tpcds-gp-prereg.md` and `tpcds-beta-prereg.md` ran them:
- each profile's own per-source model with its semi-Markov log-normal length model;
- `--process-infeasible skip` (an action with no concrete move happens without changing the state and reads as a `view`);
- step caps of 157 (ESW) and 60 (SQLShare), each log's 99th-percentile length (`process_sim.STEP_CAP`);
- β = 3.87 (the rationality dial), directed share 0.5.

The two profiles are the two that dials-dev1 ran, and they sit at opposite ends. ESW sessions are long (32–35 steps on average) and `goal_recog` leads clearly. SQLShare sessions are short (median 1 step, mean 4), so fewer than half of its directed sessions have a prefix to score, and at two to go its lead is small.

The literature base is not rerun. Its results are in `tpcds-dials-results.md`.

**The dials** (`dials.py`, unchanged; each draws from its own random stream, so a cell with a dial and the `off` cell hold the same sessions until the dial first acts):
- **Goal switching, γ:** after each step a directed session replaces its goal with probability γ. The new goal is `unrelated` (any other plant) or `related` (shares a predicate with the current state, else a field with the current goal). Baker et al. 2009 fit γ .25 and .65.
- **Stop rules at literature values** replace the model's ending, so the profile's fitted length is not used in these cells. Arrival and the cap still end a session. Gain g(t) is the row Jaccard with the active goal (1 − 1/lift without a goal).
  - aspiration a0 0.8, δ 0.018 (Sang et al. 2020);
  - cutoff c 0.325 (Seale & Rapoport 1997). The cutoff explores the first c of the step cap, which is 51 steps for ESW and 19 for SQLShare;
  - frustration k 5 and MVT w 3 (the literature gives these rules but not their parameters, so these are design-choice defaults).

**Grid** (β 3.87, directed share 0.5; 9 settings per profile and arm, 36 cells):
- **Profiles:** ESW, SQLShare.
- **Arms:** shallow-2 (start empty, two predicates to go) and shallow-1 (start in the plant's context, one to go).
- **Settings:** off; γ ∈ {.25, .65, 1} unrelated; γ .25 related; the four stop rules.

There are no anomaly, length-matched or budget cells. Those dials are not in question here.

**Methods:** `goal_recog`, `insight_global`, `insight_generic`, `attention_belief`, `predicate_relax`, `current`, `random`.

## Scoring (`tpcds_destinations.gp_eval`)

As in `tpcds-dials-prereg.md`:
- **Primary measure:** hit@5 against the goal active after each prefix's last observed step (`hit_active`), over prefixes with at least one observed step and at least two before the end (arrival, a stop rule's acceptance, or the last step). Without dials this is GP v2's directed hit@5.
- **d** = `goal_recog` − reference on `hit_active`, paired by session, with the session bootstrap (2,000 resamples, seed 0).
- **`dial_contrast`:** d(setting) − d(off), paired by session across the two cells (same seeds and sessions; a session counts when it has a scored prefix in both cells), session bootstrap.
- **Best method:** the method with the highest `hit_active` of the seven.
- A directional rule passes when the point estimate meets the threshold and the 95% interval excludes 0 on the predicted side. An equivalence rule passes when the whole 95% interval lies inside the margin.

**References, fixed from dev:**
- **Goal switching: `insight_global`** in every profile and arm, as in H7a–b. The claim is about the lead over a method that does not read the trajectory. `attention_belief` reads it too and falls with `goal_recog` when the goal moves, so a contrast against it only says which of the two falls further.
- **Stop rules: `attention_belief`** in every profile and arm. `tpcds-dials-prereg.md` took each arm's strongest competitor on dev. Here that is `attention_belief` in all four dev cells with the dials off: ESW .19 (two to go) and .30 (one to go), SQLShare .12 and .56, against `insight_global`'s .05–.09.
- Both references are reported for every cell.

## Dev evidence (seeds 0–9)

**Runs:**
- `tpcds-destinations/artifacts/dials-profiles-dev1/` (the 36 cells as specified here; 600 sessions per cell, 313 directed; `summary.md`, `analysis/cells.csv`, `analysis/summary_table.csv`).
- It took 1 h 40 min at 4 × 12 workers on the server with nothing else running.
- The `off` cells hold the β run's sessions: the first 30 sessions of every block have the same plant, length and arrival as `gp-beta-dev1`'s β 3.87 cells.
- **Other dev runs seen before this draft:** dials-dev1's ESW and SQLShare cells (300 sessions each; off, γ .25, γ 1, α 1, aspiration, the literature budget); the literature-base dev and held-out runs; GP v2 and the β run on these profiles (dev, and held-out seeds 180–199, with the dials off).

**Dials off and goal switching** (`hit_active`; n = sessions scored; GR, IG, AB = `goal_recog`, `insight_global`, `attention_belief`):

| profile, arm | setting | n | GR | IG | AB | d GR−IG [95% CI] | contrast vs off, GR−IG | contrast vs off, GR−AB | best |
|---|---|---|---|---|---|---|---|---|---|
| ESW, two to go | off | 313 | .49 | .09 | .19 | +.41 [+.36, +.46] | | | GR |
| | γ .25 U | 313 | .14 | .09 | .09 | +.05 [+.03, +.07] | −.36 [−.41, −.31] | −.24 [−.27, −.21] | GR |
| | γ .65 U | 313 | .04 | .10 | .03 | −.06 [−.07, −.04] | −.46 [−.51, −.41] | −.28 [−.32, −.25] | IG |
| | γ 1 U | 313 | .03 | .09 | .00 | −.07 [−.08, −.06] | −.48 [−.52, −.43] | −.28 [−.31, −.24] | IG |
| | γ .25 R | 313 | .17 | .08 | .10 | +.09 [+.06, +.11] | −.32 [−.37, −.27] | −.23 [−.26, −.20] | GR |
| ESW, one to go | off | 286 | .63 | .09 | .30 | +.54 [+.49, +.60] | | | GR |
| | γ .25 U | 286 | .20 | .10 | .13 | +.11 [+.08, +.14] | −.44 [−.49, −.38] | −.26 [−.30, −.22] | GR |
| | γ .65 U | 288 | .05 | .10 | .03 | −.05 [−.06, −.03] | −.59 [−.64, −.54] | −.31 [−.35, −.27] | IG |
| | γ 1 U | 292 | .03 | .09 | .00 | −.07 [−.08, −.06] | −.61 [−.66, −.56] | −.30 [−.34, −.26] | IG |
| | γ .25 R | 286 | .23 | .08 | .15 | +.16 [+.13, +.19] | −.39 [−.44, −.33] | −.24 [−.29, −.20] | GR |
| SQLShare, two to go | off | 129 | .15 | .05 | .12 | +.10 [+.03, +.16] | | | GR |
| | γ .25 U | 129 | .11 | .03 | .08 | +.08 [+.04, +.13] | −.02 [−.07, +.04] | −.01 [−.04, +.03] | GR |
| | γ .65 U | 130 | .04 | .06 | .03 | −.02 [−.06, +.02] | −.12 [−.18, −.05] | −.02 [−.06, +.01] | IG |
| | γ 1 U | 131 | .02 | .08 | .00 | −.06 [−.09, −.03] | −.15 [−.23, −.08] | −.02 [−.06, +.01] | IG |
| | γ .25 R | 129 | .10 | .04 | .08 | +.07 [+.02, +.12] | −.03 [−.08, +.02] | −.01 [−.04, +.01] | GR |
| SQLShare, one to go | off | 118 | .68 | .06 | .56 | +.62 [+.53, +.70] | | | GR |
| | γ .25 U | 118 | .39 | .03 | .32 | +.36 [+.28, +.44] | −.25 [−.35, −.17] | −.04 [−.10, +.01] | GR |
| | γ .65 U | 118 | .14 | .07 | .11 | +.07 [+.02, +.13] | −.54 [−.64, −.44] | −.08 [−.14, −.02] | GR |
| | γ 1 U | 119 | .02 | .08 | .00 | −.06 [−.09, −.03] | −.67 [−.76, −.58] | −.10 [−.16, −.04] | IG |
| | γ .25 R | 118 | .42 | .05 | .36 | +.37 [+.29, +.46] | −.24 [−.32, −.17] | −.06 [−.11, −.01] | GR |

The contrasts pair 313, 286, 129 and 118 sessions. With the dials off, d against `attention_belief` is +.30 [+.27, +.33] and +.33 [+.29, +.37] for ESW, and +.036 [+.005, +.069] and +.11 [+.05, +.18] for SQLShare.

**Stop rules at literature values** (`hit_active`; steps = mean steps of all sessions; arrive = directed arrival; "inside" = the GR−AB contrast's 95% interval lies inside ±.10):

| profile, arm | rule | steps | arrive | GR | AB | d GR−AB [95% CI] | contrast vs off, GR−AB | contrast vs off, GR−IG | best | ±.10 |
|---|---|---|---|---|---|---|---|---|---|---|
| ESW, two to go | off | 34.8 | .42 | .49 | .19 | +.30 [+.27, +.33] | | | GR | |
| | aspiration | 17.8 | .27 | .45 | .17 | +.28 [+.25, +.31] | −.02 [−.04, +.00] | −.04 [−.07, −.02] | GR | inside |
| | frustration | 6.9 | .04 | .23 | .13 | +.10 [+.08, +.13] | −.20 [−.23, −.17] | −.26 [−.30, −.22] | GR | outside |
| | MVT | 4.6 | .02 | .19 | .13 | +.06 [+.04, +.08] | −.24 [−.27, −.21] | −.31 [−.34, −.27] | GR | outside |
| | cutoff | 79.1 | .95 | .62 | .22 | +.40 [+.37, +.43] | +.11 [+.08, +.13] | +.13 [+.10, +.15] | GR | outside |
| ESW, one to go | off | 32.2 | .54 | .63 | .30 | +.33 [+.29, +.37] | | | GR | |
| | aspiration | 12.0 | .43 | .61 | .28 | +.33 [+.29, +.37] | −.00 [−.02, +.02] | −.02 [−.04, −.00] | GR | inside |
| | frustration | 5.2 | .16 | .59 | .34 | +.25 [+.21, +.29] | −.08 [−.12, −.04] | −.04 [−.08, +.00] | GR | outside |
| | MVT | 4.5 | .17 | .62 | .41 | +.20 [+.16, +.25] | −.12 [−.17, −.08] | −.01 [−.05, +.03] | GR | outside |
| | cutoff | 75.7 | .97 | .67 | .30 | +.37 [+.33, +.41] | +.04 [+.03, +.06] | +.04 [+.03, +.06] | GR | inside |
| SQLShare, two to go | off | 4.1 | .03 | .15 | .12 | +.04 [+.00, +.07] | | | GR | |
| | aspiration | 21.4 | .25 | .30 | .13 | +.17 [+.14, +.20] | +.10 [+.06, +.15] | +.12 [+.07, +.17] | GR | outside |
| | frustration | 6.3 | .04 | .17 | .12 | +.05 [+.03, +.07] | +.02 [−.01, +.06] | +.03 [−.01, +.08] | GR | inside |
| | MVT | 4.5 | .03 | .15 | .11 | +.04 [+.02, +.06] | −.00 [−.03, +.02] | +.01 [−.02, +.04] | GR | inside |
| | cutoff | 39.3 | .43 | .33 | .15 | +.18 [+.15, +.21] | +.12 [+.08, +.17] | +.16 [+.11, +.22] | GR | outside |
| SQLShare, one to go | off | 3.9 | .13 | .68 | .56 | +.11 [+.05, +.18] | | | GR | |
| | aspiration | 12.3 | .42 | .62 | .39 | +.22 [+.18, +.27] | +.07 [+.02, +.11] | −.08 [−.13, −.03] | GR | outside (upper +.109) |
| | frustration | 5.1 | .19 | .70 | .61 | +.09 [+.06, +.13] | −.01 [−.04, +.03] | +.04 [+.01, +.08] | GR | inside |
| | MVT | 4.2 | .16 | .72 | .66 | +.06 [+.03, +.09] | −.04 [−.07, −.00] | +.06 [+.03, +.10] | GR | inside |
| | cutoff | 40.5 | .60 | .63 | .40 | +.23 [+.18, +.27] | +.06 [+.01, +.10] | −.07 [−.13, −.02] | GR | outside (upper +.103) |

The stop-rule cells score 310 (SQLShare two to go) and 283 (one to go) sessions, because the rules lengthen SQLShare's sessions. Their contrasts pair the 129 and 118 sessions that are also scored with the dials off.

**What dev shows:**
- **Goal switching removes the lead on both fitted profiles.** The GR−IG contrast falls monotonically with γ in all four cells. At γ 1 `goal_recog`'s hit rate is .02–.03, it trails `insight_global` by .06–.07 with the interval below 0, and `insight_global` is the best method. The literature base gave the same reversal on held-out (−.07 in both arms).
- **On ESW the lead is already reversed at γ .65** (−.06 and −.05, intervals below 0). ESW sessions are long, so γ .65 means about 12 switches per session. On SQLShare, with 1.4–1.5 switches per session at γ .65, the lead is gone at two to go and still positive at one to go (+.07 [+.02, +.13]).
- **SQLShare at two to go is the weak cell.** Its lead over `insight_global` is +.10 [+.03, +.16] on 129 scored sessions, and it has almost no lead over `attention_belief` (+.036). The held-out β run gave the same lead at β 3.87 (+.10 [+.02, +.18], `tpcds-beta-results.md`). There is a lead to remove, but a small one, and the contrast (−.15) has the widest interval of the four.
- **The stop rules do not change the winner.** `goal_recog` is the best method in all 16 stop cells, as with the dials off, and d against `attention_belief` stays above 0 in every one (smallest: +.04 [+.02, +.06], SQLShare two to go under MVT).
- **The stop rules do change the size of the lead, which they did not on the literature base.** Eight of the 16 GR−AB contrasts are not inside ±.10 (two of them, both SQLShare one to go, by less than .01). On the literature base every contrast was within ±.06.
- **The direction follows the length the rule produces, relative to the fitted length.** Frustration and MVT cut ESW sessions from 32–35 steps to 4.5–7, and the lead shrinks (two to go: −.20 and −.24). The cutoff runs ESW to 76–79 steps, and aspiration and the cutoff run SQLShare from 4 steps to 12–40; arrival rises and the lead grows (+.04 to +.12). The literature base sat at about 12 steps, in the middle of the range the rules produce (4.4–30), and its lead was smaller to begin with.
- **Drift with the dials off is GP v2's:** undirected generated sessions against the real log have mix TV .10–.12 and length KS .07 (ESW), and mix TV .15–.21 and length KS .02 (SQLShare). The stop rules replace the length, so their length KS is .33–.98 by construction.

## Held-out protocol (run once)

**Databases.** Fresh seeds 220–229, named by no earlier pre-registration (those used 100–209; this study does not touch 210–219): shallow databases built and mined, with no method run on them. At drafting no database for these seeds exists under `data/`.

**Run:**

```sh
# from the tpcds-destinations dials worktree, at commit b7d8150, with this file frozen and committed
PREREG=tpcds-dials-profiles-prereg.md \
  STREAMS=4 WORKERS=12 artifacts/dials-profiles-dev1/run_heldout.sh
```

- **Environment:** `PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, set by the script; 4 cells at a time × 12 workers (48).
- **Databases first, one at a time.** The script builds and mines the ten databases in one process, one seed after another (`build_dbs.py`), and starts no cell until that has finished. The dials held-out run lost three cells to concurrent builds of the same database (`tpcds-dials-prereg.md`, Deviations); this order removes that race.
- **Cells:** 36 (the grid above), each `tpcds_destinations.run --families GP --sharing unique --process-fits <process-model-v1> <process-model-v2-length-lognormal> --process-profile PROFILE --process-arm ARM --process-share 0.5 --process-n 60 --process-depths <directed-v1/directed.json> --process-max-steps CAP --process-infeasible skip --process-rationality 3.87` plus the setting's flags (`run_cell.sh`, `jobs.sh`), seeds 220–229. 60 sessions per block, so 600 sessions per cell and 21,600 in all.
- **Generated-only:** 1,000 sessions per cell's setting (`process_sim generate`), for arrival and drift.
- **Analysis:** `tpcds_destinations.gp_eval` over all cells into `artifacts/dials-profiles-heldout1/analysis/`, then `artifacts/dials-profiles-dev1/summarize.py`. The script writes the analysis only when all 36 cells and all 36 generated sets exist. If a cell fails, it logs the failure to `failures.log` and stops before the analysis.
- **Guards:**
  - `run.py`, `process_sim generate` and `build_dbs.py` refuse seeds 100+ without `--prereg`;
  - the script refuses a pre-registration without a `**Frozen` line;
  - the script refuses to run when `artifacts/dials-profiles-heldout1/` exists. `RESUME=1` continues an interrupted run with the same command (finished cells are kept), and still refuses once an analysis exists. A resume is a deviation and is reported as one.
- **Tested:** a copy of the script with dev seeds 0 and 1, three cells and a scratch output directory ran through all four stages; the script itself has not been run.

**Power.** Held-out cells have as many sessions as dev cells (600), so held-out SEs equal dev's (the earlier pre-registrations had twice dev's sessions and divided by √2). SEs are the bootstrap interval's width over 3.92. The session bootstrap does not capture variation between seed sets, so directional thresholds sit at about two thirds of the dev effect, as in `tpcds-dials-prereg.md`. Power is the chance of a pass if the held-out effect equals dev's.

| Rule | Dev | SE (dev = held-out) | Threshold | Power |
|---|---|---|---|---|
| H11a ESW two to go, γ 1 U contrast | −.48 | .025 | ≤ −.32 | > .99 |
| H11b ESW one to go, γ 1 U contrast | −.61 | .027 | ≤ −.40 | > .99 |
| H11c SQLShare two to go, γ 1 U contrast | −.15 | .037 | ≤ −.10 | about .93 (flagged) |
| H11d SQLShare one to go, γ 1 U contrast | −.67 | .047 | ≤ −.45 | > .99 |
| H12a–b ESW, γ 1 U: d < 0 | −.07, −.07 | .005, .005 | ≤ 0, upper bound < 0 | > .99 |
| H12c SQLShare two to go, γ 1 U: d < 0 | −.06 | .015 | ≤ 0, upper bound < 0 | about .97 |
| H12d SQLShare one to go, γ 1 U: d < 0 | −.06 | .017 | ≤ 0, upper bound < 0 | about .94 |
| H14 ESW two to go, four rules inside ±.10 | 1 of 4 inside | .011–.017 | 95% CI inside ±.10 | < .01 |
| H14 ESW one to go | 2 of 4 inside | .009–.021 | the same | < .01 |
| H14 SQLShare two to go | 2 of 4 inside | .013–.024 | the same | < .01 |
| H14 SQLShare one to go | 2 of 4 inside | .017–.024 | the same | about .14 |
| H15a ESW two to go, frustration contrast | −.20 | .016 | ≤ −.13 | > .99 |
| H15b ESW two to go, MVT contrast | −.24 | .017 | ≤ −.16 | > .99 |
| H15c ESW one to go, MVT contrast | −.12 | .021 | ≤ −.08 | about .98 |
| H15d ESW two to go, cutoff contrast | +.11 | .011 | ≥ +.07 | > .99 |
| H15e SQLShare two to go, aspiration contrast | +.10 | .024 | ≥ +.06 | about .96 |
| H15f SQLShare two to go, cutoff contrast | +.12 | .023 | ≥ +.08 | about .96 |

H13 is categorical (the best method), so it has no SE. On dev the smallest margin behind it is SQLShare two to go with the dials off, where `goal_recog` leads `attention_belief` by .036 (SE .017).

**Runtime estimate.** The dev run is the same grid at the same size: 36 cells of 600 sessions took 1 h 40 min at 48 workers on an idle server (the two ESW cutoff cells took about an hour each and set the length). Building and mining ten databases one at a time adds about 50 minutes (about 5 minutes each, the figure `tpcds-dials-prereg.md` used; mining alone took 3 minutes per database for seeds 190–199), and the generated sessions 15–25 minutes. Estimate 3 hours on an idle server, and 6–7 hours under the load dials-dev2 saw.

## Hypotheses

`hit_active` at β 3.87, share 0.5. Each lettered rule gets its own verdict. H11–H14 ask whether the literature-base findings hold; H15 is new, from dev.

| # | Rule | Dev | Expectation |
|---|---|---|---|
| H11a | ESW, two to go: `dial_contrast` of γ 1 unrelated, `goal_recog` − `insight_global`, ≤ −0.32 with 95% upper bound < 0 | −.48 [−.52, −.43] | pass |
| H11b | ESW, one to go: the same, ≤ −0.40 | −.61 [−.66, −.56] | pass |
| H11c | SQLShare, two to go: the same, ≤ −0.10 | −.15 [−.23, −.08] | pass, uncertain: the lead to remove is small (+.10 [+.03, +.16]) and 129 sessions are scored; power about .93 |
| H11d | SQLShare, one to go: the same, ≤ −0.45 | −.67 [−.76, −.58] | pass |
| H12a–d | Each profile and arm, γ 1 unrelated: d (`goal_recog` − `insight_global`) ≤ 0 with 95% upper bound < 0 | −.07, −.07, −.06, −.06; every upper bound is below −.02 | pass (SQLShare: power about .97 and .94) |
| H13a–d | Each profile and arm: in each of the four stop cells the best method is the same as in `off` | `goal_recog` in all 16 stop cells and all four `off` cells | pass; SQLShare two to go uncertain, because with the dials off `goal_recog` leads `attention_belief` by only .036 [+.005, +.069] |
| H14a–d | Each profile and arm: the `dial_contrast` (`goal_recog` − `attention_belief`) of each of the four stop rules has its 95% CI inside ±0.10 (H9a's margin) | 8 of 16 contrasts inside; none of the four profile × arm sets is inside for all four rules | **expected fail in all four.** ESW two to go: frustration, MVT, cutoff outside. ESW one to go: frustration, MVT. SQLShare two to go: aspiration, cutoff. SQLShare one to go: aspiration and cutoff, by less than .01 (about .14 to pass) |
| H15a | ESW, two to go: `dial_contrast` (`goal_recog` − `attention_belief`) of frustration 5 ≤ −0.13 with upper bound < 0 | −.20 [−.23, −.17] | pass |
| H15b | ESW, two to go: MVT 3, ≤ −0.16 | −.24 [−.27, −.21] | pass |
| H15c | ESW, one to go: MVT 3, ≤ −0.08 | −.12 [−.17, −.08] | pass |
| H15d | ESW, two to go: cutoff .325, ≥ +0.07 with lower bound > 0 | +.11 [+.08, +.13] | pass |
| H15e | SQLShare, two to go: aspiration, ≥ +0.06 with lower bound > 0 | +.10 [+.06, +.15] | pass |
| H15f | SQLShare, two to go: cutoff .325, ≥ +0.08 with lower bound > 0 | +.12 [+.08, +.17] | pass |

**Composite readings:**
- **"Goal switching removes the lead under log-fitted action processes"** holds for a profile when its two H11 rules and its two H12 rules pass. H11 says the lead falls by most of its size; H12 says nothing is left of it at γ 1.
- **"The stopping rule does not change which method wins"** holds for a profile when its two H13 rules pass.
- **"The stopping rule leaves the lead where it was"** (H9a's margin) holds for a profile and arm when its H14 rule passes. Dev says it does not hold on these profiles, and H14 is registered so that the held-out run can say so.
- **H15** tests the dev explanation of the H14 failures: rules that cut sessions far below the fitted length shrink the lead, and rules that run them far beyond it grow the lead. H15 holds when at least five of its six rules pass.

**Descriptive (no verdict):**
- **D1:** d and contrasts for every cell and both references, including γ .25 and .65 and related goals; the trend of the contrast over γ (dev: monotone in all four).
- **D2:** d (`goal_recog` − `insight_global`) at γ .65 (dev: below 0 on ESW, −.02 [−.06, +.02] and +.07 [+.02, +.13] on SQLShare); the literature base's H7c–d failed at this γ.
- **D3:** the GR−AB contrast under switching (dev: −.28 and −.30 on ESW; −.02 and −.10 on SQLShare).
- **D4:** each stop cell's d against `attention_belief` and its interval (dev: above 0 in all 16), and the ten stop contrasts not in H15 (dev: ESW one to go frustration −.08 and cutoff +.04; SQLShare one to go aspiration +.07 and cutoff +.06; the rest within ±.04).
- **D5:** final-goal and any-goal hit, switch lag and the share of switches named per method (dev: `goal_recog` names 16–17% of ESW's switches at γ .25, in 2.6–2.7 steps, and 3% at γ 1).
- **D6:** session rates per cell: length, arrival, satisfaction, switches, how sessions end.
- **D7:** drift of generated sessions against each real log.
- **D8:** separation AUROC and false destinations per cell (dev: AUROC reaches .60 only under the aspiration rule, .71–.91).

## What a result would mean

- **H11 and H12 pass for both profiles:** the switching result does not depend on the hand-specified action process. Under two fitted processes as different as ESW and SQLShare, a goal that moves every step leaves the recogniser behind history-free mining, as on the literature base. The paper can state the finding for all three analysts.
- **H11c or H12c fails while the rest pass:** SQLShare at two to go has too small a lead and too few scored sessions to show the fall. The finding then stands for ESW and for SQLShare at one to go, and the paper says that SQLShare at two to go cannot test it.
- **H11 fails for ESW:** the switching result is specific to the literature base, and the paper must not generalise it.
- **H13 passes for both profiles:** which method wins does not depend on the stopping family, on the literature base or on the fitted profiles.
- **H13 fails:** the ranking depends on the stopping model under a fitted action process and must be reported per rule.
- **H14 fails (expected) and H15 holds:** the literature-base statement must be narrowed. The stopping rule does not change the winner, but under fitted action processes it changes the size of the lead by up to about .25, in the direction of the session length the rule produces. The literature base hid this because its lengths sit in the middle of the range the rules produce.
- **H14 passes somewhere:** in that profile and arm the lead is as insensitive to the stop rule as on the literature base, and the dev contrasts there were noise or seed-set variation.
- **H14 fails and H15 does not hold:** the stop rules move the lead on fitted profiles, but not in the way dev suggests. The paper reports the contrasts per rule without the length explanation.

## Known caveats, decided before the held-out run

- **Two profiles.** ESW and SQLShare are the extremes of session length among the GP v2 profiles. REACT-IDA, RDA and trivago are not run.
- **ESW is fitted with the old SPARQL parser** (`process-model-v3.md`). The ESW rows are results about that fitted profile.
- **A stop rule replaces the fitted length.** In the stop cells the profile contributes its action process and not its session lengths, so those cells are no longer drift-checked against the log's lengths.
- **The cutoff scales with the step cap,** so it explores 51 steps for ESW and 19 for SQLShare. Two stop rules (frustration k, MVT w) have no literature parameter.
- **SQLShare scores few sessions.** With the dials off, 129 and 118 of 313 directed sessions have a scored prefix. Its contrasts pair those sessions only.
- **The margin and the references are carried over,** not re-derived: ±.10 is H9a's margin, and `attention_belief` is the stop-rule reference because it is the strongest competitor on dev.
- **H15 comes from this dev run.** Its six rules were chosen as the stop contrasts of at least .10 on dev, so held-out effects are expected to be somewhat smaller.
- **One β (3.87)** and one directed share (0.5).
- **No further dev tuning** after `artifacts/dials-profiles-dev1`.
