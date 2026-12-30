"""Assemble summary.md from the pieces written by reproduce.py and analysis_A..E.py."""
from __future__ import annotations

import pandas as pd

import common as C

rep = pd.read_csv(C.HERE / 'reproduction.csv', dtype=str)
part = lambda n: (C.HERE / f'{n}.md').read_text()

text = f"""# Post-hoc re-aggregations for review 1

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

{C.md_table(rep)}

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

{part('A')}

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

{part('B')}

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

{part('C')}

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

{part('D')}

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

{part('E')}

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
"""
(C.HERE / 'summary.md').write_text(text)
print(len(text.splitlines()), 'lines')
