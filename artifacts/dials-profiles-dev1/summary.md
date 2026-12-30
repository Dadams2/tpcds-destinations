# Dials on the log-fitted profiles: dev run (seeds 0-9)

Dev seeds only. Nothing here is pre-registered and no held-out seed was run or built. The draft
pre-registration that uses these numbers is `search-paper` `tpcds-dials-profiles-prereg.md` (not
frozen); the held-out script is `run_heldout.sh` (not run, seeds 220-229).

**Question.** The literature base gave two results (search-paper `tpcds-dials-results.md`): goal
switching removes goal_recog's lead, and the stop rule does not change which method wins. Do they
hold when the action process is fitted to a log?

**Run.** 36 cells: the frozen GP v2 profiles ESW and SQLShare x arms shallow-2 (two to go) and
shallow-1 (one to go) x 9 settings, beta 3.87, directed share 0.5, 60 sessions per block x 10 seeds
(600 sessions per cell, 313 directed), the seven methods of the earlier runs.

- **Analysts.** Exactly as GP v2 and the beta runs: per-source fits with the semi-Markov log-normal
  length model, infeasible actions skipped, step caps 157 (ESW) and 60 (SQLShare), directed-v1
  depths (`run_cell.sh`). Check: in all four `off` cells the first 30 sessions of every block have
  the same plant, length and arrival as `gp-beta-dev1`'s beta 3.87 cells and as `dials-dev1`'s `off`
  cells (300 of 300 sessions each).
- **Settings.** off; goal switching gamma .25, .65, 1 with unrelated goals (U) and .25 with related
  goals (R); the four stop rules at literature values (aspiration a0 0.8, delta 0.018; frustration
  k 5; MVT w 3; cutoff c 0.325). A stop rule replaces the model's ending, so the fitted length is not
  used in those cells. The cutoff explores the first 51 of ESW's 157 steps and 19 of SQLShare's 60.
- **Wall-clock.** 12:07-13:47, 1 h 40 min, 4 cells at a time x 12 workers on the server with nothing else
  running (load 50-60 from this run). ESW cutoff cells took 58 and 66 minutes, the other ESW cells
  4-15, SQLShare cells 4-18. The ten dev databases already existed; `build_dbs.py` checked them one
  at a time first (1 minute). Generated sessions (`run_generate.sh`, 1,000 per setting) ran
  alongside for the first 25 minutes. Analysis 46 s. 3.28 million search points, no method timeout
  or failure.
- **Scripts.** `build_dbs.py`, `jobs.sh`, `run_all.sh`, `run_cell.sh`, `run_generate.sh`,
  `run_analysis.sh`, `summarize.py`; `analysis/cells.csv` (every measure, 95% paired
  session-bootstrap CIs from gp_eval), `analysis/summary_table.csv` (one row per cell, with
  bootstrap SEs), `analysis/grounding.csv`, `analysis/tables.md`.

Measures (gp_eval): `hit_active` = hit@5 against the goal active after each prefix, over prefixes
with one or more observed steps and two or more before the end. GR, IG, AB = goal_recog,
insight_global, attention_belief. d = GR minus a reference, paired by session. contrast = d(setting)
- d(off), paired by session (a session counts when it has a scored prefix in both cells). n is the
number of sessions scored. SQLShare sessions are short (median 1 step), so only 129 (two to go) and
118 (one to go) of its 313 directed sessions have a scored prefix with the dials off.

## Headline

**References.** attention_belief is the strongest competitor with the dials off in all four
profile x arm cells (ESW .19 and .30 against insight_global's .09; SQLShare .12 and .56 against .05
and .06). goal_recog is the best method in all four. Switching is read against insight_global, the
method that does not read the trajectory (as H7a-b did); the stop rules against attention_belief.

**Goal switching removes the lead on both fitted profiles.**

| profile, arm | lead with dials off, GR-IG | gamma 1 U: GR-IG | contrast vs off | best at gamma 1 |
|---|---|---|---|---|
| ESW, two to go | +.41 [+.36, +.46] | -.07 [-.08, -.06] | -.48 [-.52, -.43] | IG |
| ESW, one to go | +.54 [+.49, +.60] | -.07 [-.08, -.06] | -.61 [-.66, -.56] | IG |
| SQLShare, two to go | +.10 [+.03, +.16] | -.06 [-.09, -.03] | -.15 [-.23, -.08] | IG |
| SQLShare, one to go | +.62 [+.53, +.70] | -.06 [-.09, -.03] | -.67 [-.76, -.58] | IG |

- The contrast falls monotonically with gamma in all four. With a new unrelated goal every step
  goal_recog's hit rate is .02-.03 and it trails insight_global by .06-.07, the same reversal as on
  the literature base (-.07 held-out in both arms).
- On ESW the lead is already reversed at gamma .65 (-.06 and -.05, intervals below 0). ESW sessions
  are long, so gamma .65 means about 12 switches per session. On SQLShare (1.4-1.5 switches per session
  at gamma .65) it is gone at two to go (-.02 [-.06, +.02]) and still positive at one to go
  (+.07 [+.02, +.13]).
- Against attention_belief the lead also falls on ESW (-.28 and -.30) and on SQLShare at one to go
  (-.10 [-.16, -.04]); at SQLShare two to go there is almost no lead over it to lose (+.04 off,
  contrast -.02 [-.06, +.01]).
- SQLShare two to go is the weak cell: a small lead (+.10) and 129 scored sessions.
- Related goals at gamma .25 cost about as much as unrelated ones (ESW -.32 and -.39 against -.36
  and -.44).

**The stop rules do not change the winner, but on these profiles they change the size of the lead.**

goal_recog is the best method in all 16 stop cells, as with the dials off, and its lead over
attention_belief stays above 0 in every one (smallest: SQLShare two to go, MVT, +.04 [+.02, +.06]).
The contrast against off (GR-AB) is outside the +/-.10 margin the literature base stayed within
(there every contrast was within +/-.06) in half of the cells:

| profile, arm (steps with dials off) | aspiration .8/.018 | frustration 5 | MVT 3 | cutoff .325 |
|---|---|---|---|---|
| ESW, two to go (34.8) | -.02 [-.04, +.00], 17.8 steps | **-.20 [-.23, -.17]**, 6.9 | **-.24 [-.27, -.21]**, 4.6 | **+.11 [+.08, +.13]**, 79.1 |
| ESW, one to go (32.2) | -.00 [-.02, +.02], 12.0 | **-.08 [-.12, -.04]**, 5.2 | **-.12 [-.17, -.08]**, 4.5 | +.04 [+.03, +.06], 75.7 |
| SQLShare, two to go (4.1) | **+.10 [+.06, +.15]**, 21.4 | +.02 [-.01, +.06], 6.3 | -.00 [-.03, +.02], 4.5 | **+.12 [+.08, +.17]**, 39.3 |
| SQLShare, one to go (3.9) | **+.07 [+.02, +.11]**, 12.3 | -.01 [-.04, +.03], 5.1 | -.04 [-.07, -.00], 4.2 | **+.06 [+.01, +.10]**, 40.5 |

Bold: the 95% interval is not inside +/-.10 (8 of 16; the two SQLShare one-to-go cells miss by .01
or less).

- The direction follows the session length the rule produces, relative to the fitted length.
  Frustration and MVT cut ESW sessions from 32-35 steps to 4.5-7; goal_recog's hit rate at two to go
  falls from .49 to .23 and .19 and its lead shrinks. The cutoff runs ESW sessions to 76-79 steps
  (95-97% arrive) and aspiration and the cutoff run SQLShare sessions from 4 steps to 12-40; the lead
  grows.
- On the literature base the same rules moved lengths from about 12 steps to 4.4-30 and no contrast
  left +/-.06. The fitted profiles sit further from the rules' lengths (ESW much longer, SQLShare
  much shorter), and ESW's lead is larger to begin with.
- So "the stop rule does not change which method wins" carries over; "the stop rule leaves the
  lead where it was" does not.

**Other.**
- Arrival with the dials off: ESW .42 and .54, SQLShare .03 and .13. Under gamma 1 it falls to
  .03 and .11 (ESW) and .00 and .06 (SQLShare).
- Switches per session: ESW 4.0-4.4 at gamma .25, 11.7-12.8 at .65, 18.3-19.8 at 1; SQLShare
  0.5, 1.4-1.5, 2.1-2.2. goal_recog names 16-17% of switches at gamma .25 on ESW (in 2.6-2.7 steps)
  and 3% at gamma 1.
- Separation AUROC reaches .60 only under the aspiration rule (.71-.91), as on the literature base.
- Drift of undirected generated sessions against the real log, dials off: ESW mix TV .10-.12,
  length KS .07; SQLShare mix TV .15-.21, length KS .02 (GP v2's values). The stop rules replace the
  length, so their length KS is .33-.98 by construction.

**Caveats.** One dev run. SQLShare contrasts rest on 118-129 paired sessions. Frustration k and
MVT w have no literature value (design-choice defaults). The cutoff's exploration phase scales with
the step cap, so it is 51 steps for ESW and 19 for SQLShare. ESW is the profile fitted with the old
SPARQL parser (search-paper `process-model-v3.md`).

## Tables

### esw, two to go (shallow-2)

hit@5 against the active goal (`hit_active`); d = GR − reference, paired by session; contrast = d(setting) − d(off), paired by session; 95% session-bootstrap intervals; n = sessions scored; best = highest `hit_active` of the seven methods.

| setting | n | GR | IG | AB | d GR−IG | d GR−AB | contrast GR−IG | contrast GR−AB | best |
|---|---|---|---|---|---|---|---|---|---|
| off | 313 | .49 | .09 | .19 | +.41 [+.36, +.46] | +.30 [+.27, +.33] |  |  | GR |
| γ .25 U | 313 | .14 | .09 | .09 | +.05 [+.03, +.07] | +.06 [+.04, +.07] | -.36 [-.41, -.31] | -.24 [-.27, -.21] | GR |
| γ .65 U | 313 | .04 | .10 | .03 | -.06 [-.07, -.04] | +.01 [+.01, +.02] | -.46 [-.51, -.41] | -.28 [-.32, -.25] | IG |
| γ 1 U | 313 | .03 | .09 | .00 | -.07 [-.08, -.06] | +.02 [+.02, +.03] | -.48 [-.52, -.43] | -.28 [-.31, -.24] | IG |
| γ .25 R | 313 | .17 | .08 | .10 | +.09 [+.06, +.11] | +.07 [+.05, +.09] | -.32 [-.37, -.27] | -.23 [-.26, -.20] | GR |
| aspiration .8/.018 | 313 | .45 | .09 | .17 | +.36 [+.31, +.41] | +.28 [+.25, +.31] | -.04 [-.07, -.02] | -.02 [-.04, +.00] | GR |
| frustration 5 | 313 | .23 | .09 | .13 | +.15 [+.10, +.19] | +.10 [+.08, +.13] | -.26 [-.30, -.22] | -.20 [-.23, -.17] | GR |
| MVT 3 | 313 | .19 | .09 | .13 | +.10 [+.06, +.15] | +.06 [+.04, +.08] | -.31 [-.34, -.27] | -.24 [-.27, -.21] | GR |
| cutoff .325 | 313 | .62 | .09 | .22 | +.53 [+.49, +.58] | +.40 [+.37, +.43] | +.13 [+.10, +.15] | +.11 [+.08, +.13] | GR |

Sessions: mean steps (all sessions), directed arrival, goal switches per session, share ended by the stop rule, switch lag / share of switches named (GR, AB), separation AUROC; generated-only sessions: directed arrival, undirected action-mix TV and length KS against the real log.

| setting | steps | arrived | switches | satisfied | GR lag / named | AB lag / named | sep AUC | gen arrived | mix TV | len KS |
|---|---|---|---|---|---|---|---|---|---|---|
| off | 34.8 | .42 |  |  |  |  | .58 | .41 | .12 | .07 |
| γ .25 U | 38.0 | .20 | 4.44 | .00 | 2.6 / .16 | 3.2 / .20 | .58 | .19 | .12 | .07 |
| γ .65 U | 39.3 | .10 | 12.78 | .00 | 0.8 / .05 | 1.5 / .04 | .58 | .11 | .12 | .07 |
| γ 1 U | 39.7 | .03 | 19.81 | .00 | 0.0 / .03 | 0.0 / .00 | .58 | .04 | .12 | .07 |
| γ .25 R | 37.0 | .25 | 4.21 | .00 | 2.0 / .21 | 2.6 / .22 | .56 | .25 | .12 | .07 |
| aspiration .8/.018 | 17.8 | .27 | 0.00 | .86 |  |  | .91 | .31 | .22 | .73 |
| frustration 5 | 6.9 | .04 | 0.00 | .98 |  |  | .50 | .04 | .16 | .91 |
| MVT 3 | 4.6 | .02 | 0.00 | .99 |  |  | .55 | .02 | .19 | .98 |
| cutoff .325 | 79.1 | .95 | 0.00 | .31 |  |  | .47 | .93 | .08 | .72 |

### esw, one to go (shallow-1)

hit@5 against the active goal (`hit_active`); d = GR − reference, paired by session; contrast = d(setting) − d(off), paired by session; 95% session-bootstrap intervals; n = sessions scored; best = highest `hit_active` of the seven methods.

| setting | n | GR | IG | AB | d GR−IG | d GR−AB | contrast GR−IG | contrast GR−AB | best |
|---|---|---|---|---|---|---|---|---|---|
| off | 286 | .63 | .09 | .30 | +.54 [+.49, +.60] | +.33 [+.29, +.37] |  |  | GR |
| γ .25 U | 286 | .20 | .10 | .13 | +.11 [+.08, +.14] | +.07 [+.05, +.09] | -.44 [-.49, -.38] | -.26 [-.30, -.22] | GR |
| γ .65 U | 288 | .05 | .10 | .03 | -.05 [-.06, -.03] | +.02 [+.01, +.02] | -.59 [-.64, -.54] | -.31 [-.35, -.27] | IG |
| γ 1 U | 292 | .03 | .09 | .00 | -.07 [-.08, -.06] | +.02 [+.02, +.03] | -.61 [-.66, -.56] | -.30 [-.34, -.26] | IG |
| γ .25 R | 286 | .23 | .08 | .15 | +.16 [+.13, +.19] | +.08 [+.06, +.11] | -.39 [-.44, -.33] | -.24 [-.29, -.20] | GR |
| aspiration .8/.018 | 286 | .61 | .09 | .28 | +.52 [+.47, +.57] | +.33 [+.29, +.37] | -.02 [-.04, -.00] | -.00 [-.02, +.02] | GR |
| frustration 5 | 286 | .59 | .09 | .34 | +.50 [+.44, +.56] | +.25 [+.21, +.29] | -.04 [-.08, +.00] | -.08 [-.12, -.04] | GR |
| MVT 3 | 286 | .62 | .09 | .41 | +.53 [+.47, +.59] | +.20 [+.16, +.25] | -.01 [-.05, +.03] | -.12 [-.17, -.08] | GR |
| cutoff .325 | 286 | .67 | .09 | .30 | +.59 [+.54, +.64] | +.37 [+.33, +.41] | +.04 [+.03, +.06] | +.04 [+.03, +.06] | GR |

Sessions: mean steps (all sessions), directed arrival, goal switches per session, share ended by the stop rule, switch lag / share of switches named (GR, AB), separation AUROC; generated-only sessions: directed arrival, undirected action-mix TV and length KS against the real log.

| setting | steps | arrived | switches | satisfied | GR lag / named | AB lag / named | sep AUC | gen arrived | mix TV | len KS |
|---|---|---|---|---|---|---|---|---|---|---|
| off | 32.2 | .54 |  |  |  |  | .47 | .52 | .10 | .07 |
| γ .25 U | 36.1 | .29 | 3.95 | .00 | 2.7 / .17 | 3.2 / .21 | .53 | .27 | .10 | .07 |
| γ .65 U | 37.7 | .17 | 11.69 | .00 | 0.6 / .05 | 1.4 / .04 | .56 | .18 | .10 | .07 |
| γ 1 U | 38.3 | .11 | 18.33 | .00 | 0.0 / .03 | 0.0 / .00 | .57 | .10 | .10 | .07 |
| γ .25 R | 35.1 | .34 | 3.69 | .00 | 2.1 / .21 | 2.5 / .24 | .52 | .34 | .10 | .07 |
| aspiration .8/.018 | 12.0 | .43 | 0.00 | .78 |  |  | .84 | .42 | .25 | .87 |
| frustration 5 | 5.2 | .16 | 0.00 | .92 |  |  | .42 | .12 | .14 | .97 |
| MVT 3 | 4.5 | .17 | 0.00 | .91 |  |  | .47 | .12 | .14 | .98 |
| cutoff .325 | 75.7 | .97 | 0.00 | .30 |  |  | .38 | .97 | .08 | .72 |

### sqlshare, two to go (shallow-2)

hit@5 against the active goal (`hit_active`); d = GR − reference, paired by session; contrast = d(setting) − d(off), paired by session; 95% session-bootstrap intervals; n = sessions scored; best = highest `hit_active` of the seven methods.

| setting | n | GR | IG | AB | d GR−IG | d GR−AB | contrast GR−IG | contrast GR−AB | best |
|---|---|---|---|---|---|---|---|---|---|
| off | 129 | .15 | .05 | .12 | +.10 [+.03, +.16] | +.04 [+.00, +.07] |  |  | GR |
| γ .25 U | 129 | .11 | .03 | .08 | +.08 [+.04, +.13] | +.03 [-.00, +.06] | -.02 [-.07, +.04] | -.01 [-.04, +.03] | GR |
| γ .65 U | 130 | .04 | .06 | .03 | -.02 [-.06, +.02] | +.01 [+.00, +.03] | -.12 [-.18, -.05] | -.02 [-.06, +.01] | IG |
| γ 1 U | 131 | .02 | .08 | .00 | -.06 [-.09, -.03] | +.01 [+.00, +.03] | -.15 [-.23, -.08] | -.02 [-.06, +.01] | IG |
| γ .25 R | 129 | .10 | .04 | .08 | +.07 [+.02, +.12] | +.02 [-.00, +.05] | -.03 [-.08, +.02] | -.01 [-.04, +.01] | GR |
| aspiration .8/.018 | 310 | .30 | .09 | .13 | +.21 [+.16, +.26] | +.17 [+.14, +.20] | +.12 [+.07, +.17] | +.10 [+.06, +.15] | GR |
| frustration 5 | 310 | .17 | .09 | .12 | +.09 [+.04, +.13] | +.05 [+.03, +.07] | +.03 [-.01, +.08] | +.02 [-.01, +.06] | GR |
| MVT 3 | 310 | .15 | .09 | .11 | +.06 [+.02, +.11] | +.04 [+.02, +.06] | +.01 [-.02, +.04] | -.00 [-.03, +.02] | GR |
| cutoff .325 | 310 | .33 | .09 | .15 | +.24 [+.19, +.29] | +.18 [+.15, +.21] | +.16 [+.11, +.22] | +.12 [+.08, +.17] | GR |

Sessions: mean steps (all sessions), directed arrival, goal switches per session, share ended by the stop rule, switch lag / share of switches named (GR, AB), separation AUROC; generated-only sessions: directed arrival, undirected action-mix TV and length KS against the real log.

| setting | steps | arrived | switches | satisfied | GR lag / named | AB lag / named | sep AUC | gen arrived | mix TV | len KS |
|---|---|---|---|---|---|---|---|---|---|---|
| off | 4.1 | .03 |  |  |  |  | .57 | .03 | .21 | .02 |
| γ .25 U | 4.1 | .03 | 0.55 | .00 | 1.8 / .13 | 2.5 / .10 | .56 | .02 | .21 | .02 |
| γ .65 U | 4.2 | .01 | 1.49 | .00 | 0.9 / .03 | 1.3 / .02 | .57 | .01 | .21 | .02 |
| γ 1 U | 4.2 | .00 | 2.18 | .00 | 0.0 / .01 | 0.0 / .00 | .57 | .00 | .21 | .02 |
| γ .25 R | 4.1 | .04 | 0.55 | .00 | 1.6 / .13 | 2.1 / .12 | .56 | .03 | .21 | .02 |
| aspiration .8/.018 | 21.4 | .25 | 0.00 | .87 |  |  | .81 | .23 | .29 | .52 |
| frustration 5 | 6.3 | .04 | 0.00 | .98 |  |  | .51 | .06 | .23 | .73 |
| MVT 3 | 4.5 | .03 | 0.00 | .98 |  |  | .53 | .04 | .26 | .66 |
| cutoff .325 | 39.3 | .43 | 0.00 | .49 |  |  | .55 | .36 | .22 | .96 |

### sqlshare, one to go (shallow-1)

hit@5 against the active goal (`hit_active`); d = GR − reference, paired by session; contrast = d(setting) − d(off), paired by session; 95% session-bootstrap intervals; n = sessions scored; best = highest `hit_active` of the seven methods.

| setting | n | GR | IG | AB | d GR−IG | d GR−AB | contrast GR−IG | contrast GR−AB | best |
|---|---|---|---|---|---|---|---|---|---|
| off | 118 | .68 | .06 | .56 | +.62 [+.53, +.70] | +.11 [+.05, +.18] |  |  | GR |
| γ .25 U | 118 | .39 | .03 | .32 | +.36 [+.28, +.44] | +.07 [+.04, +.11] | -.25 [-.35, -.17] | -.04 [-.10, +.01] | GR |
| γ .65 U | 118 | .14 | .07 | .11 | +.07 [+.02, +.13] | +.03 [+.01, +.06] | -.54 [-.64, -.44] | -.08 [-.14, -.02] | GR |
| γ 1 U | 119 | .02 | .08 | .00 | -.06 [-.09, -.03] | +.02 [+.00, +.04] | -.67 [-.76, -.58] | -.10 [-.16, -.04] | IG |
| γ .25 R | 118 | .42 | .05 | .36 | +.37 [+.29, +.46] | +.06 [+.02, +.09] | -.24 [-.32, -.17] | -.06 [-.11, -.01] | GR |
| aspiration .8/.018 | 283 | .62 | .09 | .39 | +.52 [+.47, +.58] | +.22 [+.18, +.27] | -.08 [-.13, -.03] | +.07 [+.02, +.11] | GR |
| frustration 5 | 283 | .70 | .09 | .61 | +.61 [+.55, +.67] | +.09 [+.06, +.13] | +.04 [+.01, +.08] | -.01 [-.04, +.03] | GR |
| MVT 3 | 283 | .72 | .09 | .66 | +.63 [+.57, +.69] | +.06 [+.03, +.09] | +.06 [+.03, +.10] | -.04 [-.07, -.00] | GR |
| cutoff .325 | 283 | .63 | .09 | .40 | +.54 [+.48, +.59] | +.23 [+.18, +.27] | -.07 [-.13, -.02] | +.06 [+.01, +.10] | GR |

Sessions: mean steps (all sessions), directed arrival, goal switches per session, share ended by the stop rule, switch lag / share of switches named (GR, AB), separation AUROC; generated-only sessions: directed arrival, undirected action-mix TV and length KS against the real log.

| setting | steps | arrived | switches | satisfied | GR lag / named | AB lag / named | sep AUC | gen arrived | mix TV | len KS |
|---|---|---|---|---|---|---|---|---|---|---|
| off | 3.9 | .13 |  |  |  |  | .43 | .11 | .15 | .02 |
| γ .25 U | 4.0 | .10 | 0.51 | .00 | 2.9 / .10 | 2.8 / .09 | .46 | .07 | .15 | .02 |
| γ .65 U | 4.1 | .07 | 1.37 | .00 | 0.7 / .04 | 1.0 / .02 | .48 | .05 | .15 | .02 |
| γ 1 U | 4.1 | .06 | 2.10 | .00 | 0.0 / .01 | 0.0 / .01 | .48 | .04 | .15 | .02 |
| γ .25 R | 3.9 | .11 | 0.48 | .00 | 0.8 / .17 | 1.0 / .17 | .45 | .08 | .15 | .02 |
| aspiration .8/.018 | 12.3 | .42 | 0.00 | .78 |  |  | .71 | .40 | .24 | .33 |
| frustration 5 | 5.1 | .19 | 0.00 | .90 |  |  | .39 | .16 | .18 | .73 |
| MVT 3 | 4.2 | .16 | 0.00 | .92 |  |  | .42 | .15 | .18 | .66 |
| cutoff .325 | 40.5 | .60 | 0.00 | .26 |  |  | .45 | .62 | .18 | .96 |

