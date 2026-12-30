# Behaviour dials for process-model analysts: pre-registration

**Frozen 2026-12-07, before any held-out run.** The protocol is the search-paper commit that made this line. After it, this file changes only by an appended, dated "Deviations" section.

This extends `tpcds-beta-prereg.md` (the rationality dial, frozen at `9fe0e60`). That study held
the fitted action process fixed and turned how purposefully a directed analyst moves. This one
turns four other behaviours the literature describes and the benchmark so far fixed: whether the
goal changes, whether the analyst chases anomalies, when it is satisfied, and whether its budget
grows with success.

**The question.** Does the recogniser's lead depend on behaviours that the planted benchmark held
fixed? If the goal moves, a method that infers the goal from the trajectory should lose its lead,
since the trajectory points at a goal that is no longer the target. If the analyst adopts what it
stumbles on, a method that reads the trajectory should gain on one that only looks locally. The
stopping rule and the budget change how long sessions are and where they end; we test whether
they change which method wins.

## The benchmark

**Code:**
- `tpcds-destinations`, branch `dials`, commit `42176b4` (`ba7de26` plus a test-only change: the golden-digest test skips unless `PYTHONHASHSEED=0`) (dials in `dials.py`, `d98f79f`; the
  literature base's feasible redraw `e32971c`; paired dial contrasts in `gp_eval`, `b7730da`;
  `42176b4` adds the dev-2 outputs and the held-out script, with no change to the generator or the
  analysis);
- `query-data-predictor`, branch `process-model`, commit `3a2cdfd` (unchanged since GP v2).

**Inputs (SHA-256):**
- `presets/literature.json` (the literature base model): `d3a23a7f1247b0bee31296189e7770cec56ee3b0d9201ae7f3afcce627e2d122`
- `presets/literature-base.json` (its preset): `9dfef329ee29e3e8723161fc6c9cb88a51bb4be802adc7e378e38cb634f08311`

**Analyst: the literature base** (`tpcds-destinations/DIALS.md`). A hand-specified model in the
process model's format, built from the literature rather than fitted to a log:
- two strategies, theorists (.35) and experimenters (.65), with mean lengths of 9.3 and 18.4 steps
  after the first (Klahr 2000, Table 4.2);
- actions from Rieh & Xie's reformulation shares (parallel → pivot, specification → add,
  generalization → drop, synonym → tune, format → view, resource → switch), a group share from
  Klahr's experiments without a hypothesis, and a 10% backtrack share (design choice);
- β = 3.87 (rationality dial), directed share 0.5, step cap 60;
- an action with no concrete move in the current state is redrawn among the kinds that have one
  (`--process-infeasible feasible`).

The frozen GP v2 profiles are not part of this test. dials-dev1 ran ESW and SQLShare with some
dials; they are reported there only.

**The dials** (`dials.py`; each draws from its own random stream, so a cell with a dial and the
`off` cell hold the same sessions until the dial first acts):
- **Goal switching, γ:** after each step a directed session replaces its goal with probability γ,
  with a new goal that is `unrelated` (any other plant) or `related` (shares a predicate with the
  current state, else a field with the current goal). Baker et al. 2009 fit γ .25 and .65.
- **Anomaly response, α:** before each step the analyst checks its display for an anomaly (a state
  within one predicate of a plant that is not its goal, else an atom with lift ≥ 2). It engages
  with probability α and then replicates, investigates or adopts, in Dunbar's 2000 shares (adopt .08,
  weighted up by repeat sightings). Undirected sessions can adopt a goal this way.
- **Stop rules** replace the model's ending; arrival and the cap still end a session. Gain g(t) is
  the row Jaccard with the active goal (1 − 1/lift without a goal).
  - Literature values (primary): aspiration a0 0.8, δ 0.018 (Sang et al. 2020); cutoff c 0.325 (Seale &
    Rapoport 1997); frustration k 5 and MVT w 3 (the literature gives these rules but not their
    parameters, so these are design-choice defaults).
  - Length-matched values (control), chosen on dev so the mean session length equals the base's:
    shallow-2 aspiration a0 0.9, frustration k 9, MVT w 10, cutoff c 0.06; shallow-1 a0 1.0, k 11,
    w 11, c 0.02 (`artifacts/dials-dev2/calibration.md`).
- **Budget (Green's rule):** the session may take b0 + g × gains steps. Fixed b0 15 (g 0), escalating
  b0 15 g 3, and the literature value b0 5 g 3 (Payne et al. 2007 at 6 s per step).

**Grid** (β 3.87, directed share 0.5, both arms; 20 settings per arm, 40 cells):
- **Arms:** shallow-2 (start empty, two predicates to go) and shallow-1 (start in the plant's
  context, one to go).
- **Settings:** off; γ ∈ {.1, .25, .65, 1} unrelated; γ ∈ {.25, 1} related; α ∈ {.5, 1}; four stop
  rules at literature values; four at length-matched values; budget fixed, escalating, literature.

**Methods:** `goal_recog`, `insight_global`, `insight_generic`, `attention_belief`,
`predicate_relax`, `current`, `random`.

## Scoring (`tpcds_destinations.gp_eval`)

- **Primary measure:** hit@5 against the goal active after each prefix's last observed step
  (`hit_active`), over prefixes with at least one observed step and at least two before the end
  (arrival, a stop rule's acceptance, or the last step). Every session with an active goal counts,
  including undirected sessions after they adopt one. Without dials this is GP v2's directed
  hit@5.
- **d** = `goal_recog` − reference on `hit_active`, paired by session, with the session bootstrap
  (2,000 resamples, seed 0). The reference is `insight_global` at two to go and `attention_belief`
  at one to go (each arm's strongest competitor on dev).
- **`dial_contrast`:** d(setting) − d(off), paired by session across the two cells (same seeds and
  sessions), session bootstrap.
- **`arrival_contrast`:** directed arrival under escalation minus the fixed budget with the same b0,
  paired by session.
- A directional rule passes when the point estimate meets the threshold and the 95% interval
  excludes 0 on the predicted side. An equivalence rule passes when the whole 95% interval lies
  inside the margin.

## Dev evidence (seeds 0–9)

**Runs:**
- `tpcds-destinations/artifacts/dials-dev1/` (dials on the literature base with GP v2's `skip`
  realisation, plus ESW and SQLShare) and `artifacts/dials-dev2/` (the literature base as frozen
  here; 88 cells, β 3.87 and ∞, 300 sessions per cell, about 161 directed).
- Dev-2 took 4 h 07 min at 5 × 8 workers on the server under load 130–150 from other jobs.
- **Other dev runs seen before this draft:** the unit tests (seed 999), length calibration
  (generate only), and dials-dev1.

**β 3.87, `hit_active`, from `artifacts/dials-dev2/analysis/cells.csv`:**

| arm | setting | `goal_recog` | `insight_global` | `attention_belief` | d [95% CI] | contrast vs off [95% CI] |
|---|---|---|---|---|---|---|
| shallow-2 | off | .31 | .08 | .22 | GR−IG +.23 [+.17, +.30] | |
| shallow-2 | γ .25 U | .20 | .09 | .14 | +.12 [+.06, +.17] | −.11 [−.18, −.05] |
| shallow-2 | γ .65 U | .06 | .09 | .04 | −.03 [−.06, .00] | −.26 [−.32, −.20] |
| shallow-2 | γ 1 U | .02 | .10 | .00 | −.09 [−.11, −.07] | −.32 [−.39, −.25] |
| shallow-2 | γ 1 R | .07 | .09 | .04 | −.03 [−.06, −.00] | −.26 [−.33, −.20] |
| shallow-2 | α 1 | .27 | .09 | .24 | +.18 [+.11, +.25] | −.07 [−.13, −.02] |
| shallow-1 | off | .23 | .09 | .38 | GR−AB −.14 [−.19, −.10] | |
| shallow-1 | γ 1 U | .02 | .11 | .00 | GR−IG −.09 [−.12, −.07] | GR−IG −.24 [−.31, −.17] |
| shallow-1 | γ .65 U | .04 | .10 | .05 | GR−IG −.06 [−.09, −.03] | GR−IG −.21 [−.28, −.14] |
| shallow-1 | α .5 | .36 | .09 | .39 | GR−AB −.03 [−.07, +.01] | +.11 [+.05, +.17] |
| shallow-1 | α 1 | .53 | .06 | .49 | GR−AB +.04 [+.02, +.07] | +.19 [+.12, +.26] |

**Stop rules and budgets, β 3.87** (contrast vs off on d; mean steps of all sessions; the base is
12.5 at two to go and 11.7 at one to go):

| arm | rule | steps | contrast | arm | steps | contrast |
|---|---|---|---|---|---|---|
| | **literature values** | | **GR−IG, shallow-2** | | | **GR−AB, shallow-1** |
| | aspiration .8/.018 | 10.9 | −.01 [−.04, +.02] | | 7.8 | +.01 [−.02, +.03] |
| | frustration 5 | 7.1 | −.02 [−.06, +.01] | | 5.1 | +.02 [−.02, +.06] |
| | MVT 3 | 4.6 | −.05 [−.09, −.02] | | 4.5 | −.01 [−.05, +.03] |
| | cutoff .325 | 29.5 | +.00 [−.03, +.04] | | 28.9 | −.01 [−.03, +.02] |
| | **length-matched** | | | | | |
| | aspiration | 12.4 | +.00 [−.03, +.04] | | 11.8 | −.01 [−.03, +.02] |
| | frustration | 12.2 | −.01 [−.04, +.02] | | 11.4 | +.02 [−.00, +.05] |
| | MVT | 12.2 | −.00 [−.03, +.03] | | 11.9 | +.01 [−.01, +.04] |
| | cutoff | 12.2 | −.12 [−.16, −.08] | | 9.8 | +.05 [+.01, +.10] |
| | **budgets** | | | | | |
| | fixed b0 15 | 12.9 | −.02 [−.04, +.01] | | 12.2 | +.00 [−.02, +.03] |
| | escalating b0 15 g 3 | 17.3 | −.01 [−.04, +.02] | | 13.7 | +.00 [−.02, +.03] |
| | literature b0 5 g 3 | 7.8 | −.04 [−.07, −.01] | | 5.3 | +.02 [−.02, +.06] |

The best method (highest `hit_active`) is `goal_recog` in every shallow-2 stop and budget cell and
`attention_belief` in every shallow-1 one, as in `off`.

**Escalation and arrival, shallow-2, β 3.87:** directed arrival .54 (fixed b0 15) → .60 (escalating),
paired +.06 [+.03, +.10]; generated sessions .50 → .58. At shallow-1 it is exactly 0: the step that
gains is the arriving step, so the extra budget is never used before arrival.

**What dev shows:**
- **Goal switching removes the lead, as it should.** The contrast falls monotonically with γ in both
  arms. With unrelated goals d turns negative at γ .65 and stays below 0 at γ 1, where the active goal
  changes every step and `goal_recog`'s hit rate (.02) is about its any-plant rate on undirected
  sessions divided by the 24 plants. Related goals erode it more slowly (two to go, γ 1 R: −.26).
- **Adoption reverses the one-to-go comparison.** With dials off, `attention_belief` beats
  `goal_recog` at one to go. With α 1, nearly every undirected session adopts a nearby plant and
  `goal_recog` leads. At two to go adoption is rarer (19% of undirected sessions) and lowers the
  lead slightly.
- **Stopping and budgets change lengths, not the winner.** At literature values sessions are 4.5 to
  29.5 steps long against about 12 for the base, and every contrast is within ±.05. The
  length-matched control is null except for cutoff, whose short exploration phase accepts an early
  weak record.
- **Drift.** Undirected sessions' drawn actions are TV .167 (two to go) and .075 (one to go) from the
  specified mix, down from .246 and .113 with `skip`. The rest is structural: no pivot, tune or drop
  exists from an empty state.

## Held-out protocol (run once)

**Databases.** Fresh seeds 200–209, used by no earlier pre-registration (they used 100–199): shallow
databases built and mined, with no method run on them.

**Run:**

```sh
# from the tpcds-destinations dials worktree, at commit 42176b4, with this file frozen and committed
PREREG=tpcds-dials-prereg.md \
  STREAMS=4 WORKERS=12 artifacts/dials-dev2/run_heldout.sh
```

- **Environment:** `PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, set by the script;
  4 cells at a time × 12 workers (48).
- **Cells:** 40 (the grid above), each `tpcds_destinations.run --families GP --sharing unique
  --process-preset literature-base --process-arm ARM --process-share 0.5 --process-n 60
  --process-infeasible feasible --process-rationality 3.87` plus the setting's flags, seeds 200–209.
  60 sessions per block, so 600 sessions per cell and 24,000 in all.
- **Generated-only:** 1,000 sessions per cell's setting (`process_sim generate`), for arrival and drift.
- **Analysis:** `tpcds_destinations.gp_eval` over all cells into `artifacts/dials-heldout1/analysis/`,
  then `artifacts/dials-dev2/summarize.py`.
- **Guards:**
  - `run.py` and `process_sim generate` refuse seeds 100+ without `--prereg`;
  - the script refuses a pre-registration without a `**Frozen` line and an existing analysis
    directory.

**Power.** Held-out cells have twice dev's sessions, so held-out SEs are dev's divided by √2. The
session bootstrap does not capture variation between seed sets; as in the β pre-registration,
directional thresholds sit about two held-out SEs below the dev effect.

| Rule | Dev | Dev SE | Held-out SE | Threshold | Power |
|---|---|---|---|---|---|
| H7a shallow-2, γ 1 U contrast | −.32 | .034 | .024 | ≤ −.22 | > .99 |
| H7b shallow-1, γ 1 U contrast | −.24 | .035 | .025 | ≤ −.16 | about .99 |
| H7c shallow-2, γ .65 U d < 0 | −.03 | .016 | .011 | ≤ 0, upper bound < 0 | about .75 (flagged) |
| H7d shallow-1, γ .65 U d < 0 | −.06 | .015 | .011 | ≤ 0, upper bound < 0 | > .99 |
| H8a shallow-1, α 1 contrast (GR−AB) | +.19 | .037 | .026 | ≥ +.12 | about .99 |
| H8b shallow-1, α 1 d (GR−AB) > 0 | +.04 | .013 | .009 | ≥ +.02, lower bound > 0 | about .97 |
| H9a literature stop rules, equivalence | max abs .05 | ≤ .020 | ≤ .014 | 95% CI inside ±.10 | about .95 for MVT at two to go, > .99 for the rest |
| H10 shallow-2 arrival, escalating − fixed | +.06 | .017 | .012 | ≥ +.04 | about .95 |

**Runtime estimate.** Dev-2 ran 88 cells of 300 sessions in 4 h 07 min at 40 workers under load
130–150 (about 9,000 core-seconds per cell of 300). Held-out runs 40 cells of 600 sessions (about
720,000 core-seconds of the same work), plus building and mining 10 databases (about 5 minutes each,
in parallel) and the generated runs (about 30 minutes). Estimate 4–5 hours at 48 workers on a lightly
loaded server, and up to 8 hours under the load dev-2 saw.

## Hypotheses

`hit_active` at β 3.87, share 0.5.

| # | Rule | Dev | Expectation |
|---|---|---|---|
| H7a | Two to go: `dial_contrast` of γ 1 unrelated, `goal_recog` − `insight_global`, ≤ −0.22 | −.32 [−.39, −.25] | pass |
| H7b | One to go: the same, `goal_recog` − `insight_global`, ≤ −0.16 | −.24 [−.31, −.17] | pass |
| H7c | Two to go, γ .65 unrelated: d (`goal_recog` − `insight_global`) ≤ 0 with 95% upper bound < 0 | −.03 [−.06, .00] | uncertain (power about .75) |
| H7d | One to go, γ .65 unrelated: the same | −.06 [−.09, −.03] | pass |
| H8a | One to go: `dial_contrast` of α 1, `goal_recog` − `attention_belief`, ≥ +0.12 | +.19 [+.12, +.26] | pass |
| H8b | One to go, α 1: d (`goal_recog` − `attention_belief`) ≥ +0.02 with lower bound > 0, and with dials off d ≤ −0.05 with upper bound < 0 (the comparison flips) | +.04 [+.02, +.07]; off −.14 [−.19, −.10] | pass |
| H9a | Literature-value stop rules (aspiration, frustration, MVT, cutoff), each arm: `dial_contrast` 95% CI inside ±0.10 (GR−IG at two to go, GR−AB at one to go), and the best method unchanged from `off` | all within ±.05; winner unchanged in 8/8 | pass (expected null) |
| H9b | Length-matched control: aspiration, frustration and MVT the same as H9a | within ±.03 | pass (expected null) |
| H10 | Two to go: `arrival_contrast`, escalating (b0 15, g 3) − fixed (b0 15), ≥ +0.04 with lower bound > 0 | +.06 [+.03, +.10] | pass |

**H7** ("goal switching removes the recogniser's lead") holds when H7a and H7b pass; H7c–d test
that the lead turns negative by γ .65, not only that it shrinks. **H8** holds when H8a and H8b pass.
**H9** ("the stopping rule does not change which method wins") holds when H9a passes in both arms;
H9b is its control at equal length. **H10** is a check that escalation does what it is built to do;
by construction it cannot lower arrival, so the test is of its size.

**Descriptive (no verdict):**
- **D1:** d and contrasts for every cell and both references, including γ .1 and .25 and related
  goals; the trend of the contrast over γ ranks (dev: monotone in every arm).
- **D2:** final-goal and any-goal hit@5, switch lag and the share of switches named per method
  (dev: `goal_recog` names a new goal in about 2–4 steps when it does; it names 25–34% of switches at γ .1 and 1–2% at γ 1 unrelated).
- **D3:** the length-matched cutoff, expected to lower d at two to go (dev −.12 [−.16, −.08]).
- **D4:** α .5 and the two-to-go α cells (dev: two to go α 1 lowers the lead, −.07 [−.13, −.02]).
- **D5:** escalation at one to go (dev: exactly 0 by construction) and the literature budget.
- **D6:** session rates per cell: length, arrival, satisfaction, adoption, anomalies noticed,
  how sessions end.
- **D7:** drift of generated sessions against the literature base's specified mix and lengths.
- **D8:** separation AUROC and false destinations per cell.

## What a result would mean

- **H7 passes:** the recogniser's advantage depends on the analyst keeping one goal. A destination
  benchmark whose analysts never change their goal overstates it, by about the dev contrast at
  γ = 1. The benchmark then has a working dial from fixed-goal to goal-free behaviour.
- **H7c fails while H7a–b pass:** at γ .65 the lead is gone but not reversed at two to go; the sign
  flip needs nearly every step to switch.
- **H8 passes:** when analysts adopt what they stumble on, trajectory-based recognition beats the
  local heuristic that wins with a fixed goal; serendipity changes which method to deploy.
- **H9 passes:** across the four stopping families in the literature, how an analyst decides it is
  done does not change which method wins, even though session lengths range from about 5 to 30
  steps. A failure would mean the method ranking depends on the stopping model and must be reported
  per family.
- **H10 fails:** escalation has too little room before the cap or arrival to matter at these
  lengths.

## Known caveats, decided before the held-out run

- **The literature base is hand-specified,** not fitted. Its parameters come from studies of
  scientists and web searchers, mapped onto this action vocabulary by design choices listed in
  `DIALS.md`.
- **Drift remains** (drawn-action TV .167 at two to go): from an empty state no pivot, tune or drop
  exists.
- **Two stop rules have no literature parameter** (frustration k, MVT w); their "literature values"
  are design-choice defaults.
- **Length matching is on dev seeds** and may miss on held-out by a step or so; lengths are reported.
- **Arms differ by design:** at one to go the start state already carries the destination's first
  predicate, and `attention_belief` is the stronger reference there.
- **One β (3.87).** Dev ran β ∞ too; it changes magnitudes, not signs.
- **No further dev tuning** after `artifacts/dials-dev2`.
