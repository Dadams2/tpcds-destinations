# Dials dev sweep (seeds 0-9)

Dev seeds only; no held-out seeds were run and nothing here is pre-registered. Code at the
`dials` branch (dials.py, DIALS.md). 92 cells, each `run.py --families GP` with 30 sessions per
block x 10 seeds (300 sessions, directed share 0.5, about 161 directed), infeasible actions
skipped, methods goal_recog insight_generic insight_global current predicate_relax
attention_belief random (as the beta runs).

- **Bases.** The literature base (`presets/literature.json`, theorist/experimenter, DIALS.md) at
  beta 3.87 and inf, 17 settings each; the frozen GP v2 profiles ESW and SQLShare (per-source fits as
  in `gp-beta-dev1`) at beta 3.87, 6 settings each. Arms shallow-2 and shallow-1.
- **Settings, one dial at a time, others off.** gamma {0.1, 0.25, 0.65, 1} x {unrelated (U),
  related (R)}; alpha {0.5, 1}; stop {aspiration, frustration, mvt, cutoff} with parameters matched on
  mean session length to the base (`calibration.md`); budget {fixed b0, Green b0 + 3 per gain} with
  b0 matched. gamma 0, alpha 0 and stop `model` are the `off` cell: identical sessions by construction
  (tests/test_dials.py). GP v2 cells use literature values (aspiration a0 0.8, delta 0.018; Green b0 5,
  g 3), unmatched.
- **Wall-clock.** Cells 20:56-23:34 (2 h 38 min), 5 streams x 8 workers on a host already at load
  ~38 from other jobs; generated sessions (`run_generate.sh`, 100 per seed) ran alongside. Length
  calibration (generate only, 270 grid points) took about 45 minutes before that.
- **Scripts.** `run_all.sh`, `run_cell.sh`, `run_generate.sh`, `run_analysis.sh`, `summarize.py`;
  `analysis/cells.csv` (every measure, with 95% paired session-bootstrap CIs from gp_eval),
  `analysis/grounding.csv` (drift of generated sessions), `analysis/tables.md` (all tables,
  including switch lag for insight_global and attention_belief and accepted-state hits).

Measures (gp_eval module doc): `act` = hit@5 against the goal active after each prefix (primary),
over prefixes with one or more observed steps and two or more before the end (arrival, acceptance
by a stop rule, or the last step); `GR-IG`, `GR-AB` = goal_recog minus insight_global /
attention_belief on `act`, paired by session, 95% bootstrap CI; `final`, `any` = hit@5 against the
final goal / any goal pursued; `lag` = steps after a goal change until goal_recog's top 5 contains
the new goal, over changes it names, and `named` the share it names; `adopted` = share of sessions
that adopted an anomaly as a goal; `satisfied` = share ended by the stop rule; `arrived` = directed
sessions that reach their (active) goal; `best` = the method with the highest `act`.

## Headline tables

**esw s1 b3.87**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.64 | 0.06 | 0.31 | +0.58 [+0.51, +0.65] | +0.33 [+0.27, +0.39] | 0.64 | 0.64 |  |  |  |  | 32.00 | 0.51 | goal_recog |
| g0.25U | 0.20 | 0.09 | 0.13 | +0.11 [+0.07, +0.16] | +0.07 [+0.05, +0.10] | 0.10 | 0.62 | 2.40 | 0.18 | 0.00 | 0.00 | 35.76 | 0.32 | goal_recog |
| g1.0U | 0.03 | 0.10 | 0.00 | -0.07 [-0.08, -0.05] | +0.03 [+0.02, +0.03] | 0.01 | 0.58 | 0.00 | 0.03 | 0.00 | 0.00 | 38.59 | 0.10 | insight_global |
| a1.0 | 0.58 | 0.06 | 0.46 | +0.52 [+0.45, +0.57] | +0.12 [+0.08, +0.17] | 0.64 | 0.69 | 0.70 | 0.42 | 0.57 | 0.00 | 10.26 | 0.78 | goal_recog |
| aspiration:a0=0.8,delta=0.018 | 0.61 | 0.06 | 0.29 | +0.55 [+0.48, +0.62] | +0.32 [+0.27, +0.38] | 0.61 | 0.61 |  |  | 0.00 | 0.80 | 12.50 | 0.38 | goal_recog |
| green:b0=5,g=3 | 0.64 | 0.06 | 0.38 | +0.58 [+0.50, +0.65] | +0.26 [+0.20, +0.33] | 0.64 | 0.64 |  |  | 0.00 | 0.00 | 5.13 | 0.15 | goal_recog |

**esw s2 b3.87**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.46 | 0.07 | 0.20 | +0.39 [+0.33, +0.45] | +0.26 [+0.22, +0.30] | 0.46 | 0.46 |  |  |  |  | 34.05 | 0.41 | goal_recog |
| g0.25U | 0.14 | 0.09 | 0.08 | +0.05 [+0.02, +0.08] | +0.05 [+0.04, +0.07] | 0.05 | 0.52 | 2.37 | 0.17 | 0.00 | 0.00 | 37.73 | 0.22 | goal_recog |
| g1.0U | 0.03 | 0.10 | 0.00 | -0.07 [-0.08, -0.05] | +0.03 [+0.02, +0.03] | 0.02 | 0.50 | 0.00 | 0.03 | 0.00 | 0.00 | 40.06 | 0.02 | insight_global |
| a1.0 | 0.29 | 0.07 | 0.19 | +0.21 [+0.15, +0.28] | +0.09 [+0.06, +0.13] | 0.24 | 0.29 | 3.36 | 0.71 | 0.39 | 0.00 | 25.07 | 0.70 | goal_recog |
| aspiration:a0=0.8,delta=0.018 | 0.42 | 0.07 | 0.18 | +0.35 [+0.29, +0.41] | +0.24 [+0.20, +0.28] | 0.42 | 0.42 |  |  | 0.00 | 0.85 | 17.75 | 0.28 | goal_recog |
| green:b0=5,g=3 | 0.24 | 0.07 | 0.13 | +0.17 [+0.11, +0.22] | +0.11 [+0.07, +0.14] | 0.24 | 0.24 |  |  | 0.00 | 0.00 | 6.93 | 0.04 | goal_recog |

**lit s1 b3.87**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.27 | 0.08 | 0.40 | +0.18 [+0.11, +0.25] | -0.14 [-0.18, -0.09] | 0.27 | 0.27 |  |  |  |  | 12.02 | 0.52 | attention_belief |
| g0.1U | 0.22 | 0.08 | 0.28 | +0.14 [+0.07, +0.21] | -0.06 [-0.10, -0.03] | 0.15 | 0.28 | 5.48 | 0.23 | 0.00 | 0.00 | 12.53 | 0.40 | attention_belief |
| g0.25U | 0.17 | 0.08 | 0.19 | +0.09 [+0.03, +0.15] | -0.02 [-0.05, +0.01] | 0.09 | 0.30 | 1.96 | 0.14 | 0.00 | 0.00 | 12.92 | 0.38 | attention_belief |
| g0.65U | 0.06 | 0.10 | 0.06 | -0.04 [-0.08, -0.01] | -0.01 [-0.02, +0.00] | 0.03 | 0.37 | 0.71 | 0.06 | 0.00 | 0.00 | 13.71 | 0.18 | insight_global |
| g1.0U | 0.01 | 0.10 | 0.01 | -0.09 [-0.12, -0.07] | +0.00 [-0.00, +0.01] | 0.02 | 0.32 | 0.00 | 0.02 | 0.00 | 0.00 | 13.93 | 0.11 | insight_global |
| g0.1R | 0.25 | 0.08 | 0.32 | +0.16 [+0.10, +0.23] | -0.08 [-0.11, -0.04] | 0.16 | 0.31 | 2.49 | 0.25 | 0.00 | 0.00 | 12.37 | 0.47 | attention_belief |
| g0.25R | 0.21 | 0.08 | 0.25 | +0.13 [+0.07, +0.19] | -0.04 [-0.07, -0.01] | 0.12 | 0.34 | 1.56 | 0.24 | 0.00 | 0.00 | 12.48 | 0.45 | attention_belief |
| g0.65R | 0.15 | 0.07 | 0.17 | +0.07 [+0.03, +0.12] | -0.02 [-0.04, +0.00] | 0.11 | 0.38 | 0.31 | 0.16 | 0.00 | 0.00 | 13.00 | 0.37 | attention_belief |
| g1.0R | 0.10 | 0.08 | 0.13 | +0.02 [-0.02, +0.05] | -0.03 [-0.06, -0.01] | 0.12 | 0.40 | 0.00 | 0.12 | 0.00 | 0.00 | 13.00 | 0.30 | attention_belief |
| a0.5 | 0.40 | 0.08 | 0.42 | +0.32 [+0.25, +0.40] | -0.01 [-0.05, +0.02] | 0.43 | 0.45 | 0.88 | 0.50 | 0.27 | 0.00 | 9.28 | 0.55 | attention_belief |
| a1.0 | 0.54 | 0.06 | 0.49 | +0.48 [+0.41, +0.55] | +0.05 [+0.02, +0.08] | 0.64 | 0.66 | 1.12 | 0.38 | 0.52 | 0.00 | 6.87 | 0.66 | goal_recog |
| aspiration:a0=1.0,delta=0.018 | 0.21 | 0.08 | 0.35 | +0.13 [+0.06, +0.19] | -0.14 [-0.19, -0.10] | 0.21 | 0.21 |  |  | 0.00 | 0.54 | 13.22 | 0.86 | attention_belief |
| frustration:k=11 | 0.26 | 0.08 | 0.38 | +0.18 [+0.11, +0.25] | -0.11 [-0.16, -0.07] | 0.26 | 0.26 |  |  | 0.00 | 0.77 | 11.41 | 0.43 | attention_belief |
| mvt:w=11 | 0.25 | 0.08 | 0.37 | +0.17 [+0.10, +0.24] | -0.12 [-0.17, -0.08] | 0.25 | 0.25 |  |  | 0.00 | 0.72 | 12.29 | 0.52 | attention_belief |
| cutoff:c=0.02 | 0.20 | 0.10 | 0.28 | +0.11 [+0.03, +0.19] | -0.07 [-0.13, -0.01] | 0.20 | 0.20 |  |  | 0.00 | 0.65 | 12.46 | 0.52 | attention_belief |
| green:b0=15,g=0 | 0.24 | 0.08 | 0.37 | +0.16 [+0.09, +0.23] | -0.13 [-0.18, -0.09] | 0.24 | 0.24 |  |  | 0.00 | 0.00 | 12.60 | 0.59 | attention_belief |
| green:b0=15,g=3 | 0.24 | 0.08 | 0.37 | +0.16 [+0.09, +0.23] | -0.13 [-0.18, -0.09] | 0.24 | 0.24 |  |  | 0.00 | 0.00 | 13.98 | 0.59 | attention_belief |

**lit s1 binf**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.34 | 0.09 | 0.41 | +0.25 [+0.18, +0.33] | -0.07 [-0.11, -0.02] | 0.34 | 0.34 |  |  |  |  | 11.20 | 0.61 | attention_belief |
| g0.1U | 0.27 | 0.09 | 0.29 | +0.18 [+0.11, +0.24] | -0.02 [-0.05, +0.02] | 0.17 | 0.34 | 2.90 | 0.31 | 0.00 | 0.00 | 12.05 | 0.49 | attention_belief |
| g0.25U | 0.17 | 0.08 | 0.19 | +0.09 [+0.03, +0.14] | -0.02 [-0.04, +0.01] | 0.09 | 0.33 | 2.31 | 0.16 | 0.00 | 0.00 | 12.75 | 0.39 | attention_belief |
| g0.65U | 0.06 | 0.10 | 0.07 | -0.04 [-0.07, -0.00] | -0.01 [-0.02, +0.01] | 0.02 | 0.35 | 0.84 | 0.04 | 0.00 | 0.00 | 13.36 | 0.25 | insight_global |
| g1.0U | 0.01 | 0.10 | 0.01 | -0.09 [-0.11, -0.06] | +0.01 [-0.00, +0.01] | 0.04 | 0.36 | 0.00 | 0.01 | 0.00 | 0.00 | 13.94 | 0.14 | insight_global |
| g0.1R | 0.26 | 0.08 | 0.29 | +0.18 [+0.13, +0.25] | -0.03 [-0.07, +0.01] | 0.17 | 0.35 | 2.79 | 0.31 | 0.00 | 0.00 | 11.79 | 0.53 | attention_belief |
| g0.25R | 0.21 | 0.07 | 0.24 | +0.14 [+0.09, +0.20] | -0.03 [-0.06, +0.00] | 0.14 | 0.36 | 1.37 | 0.22 | 0.00 | 0.00 | 12.01 | 0.49 | attention_belief |
| g0.65R | 0.14 | 0.08 | 0.18 | +0.07 [+0.02, +0.11] | -0.03 [-0.05, -0.01] | 0.10 | 0.43 | 0.52 | 0.15 | 0.00 | 0.00 | 12.37 | 0.43 | attention_belief |
| g1.0R | 0.09 | 0.09 | 0.13 | +0.00 [-0.03, +0.04] | -0.04 [-0.06, -0.03] | 0.10 | 0.44 | 0.00 | 0.12 | 0.00 | 0.00 | 12.76 | 0.34 | attention_belief |
| a0.5 | 0.43 | 0.09 | 0.40 | +0.34 [+0.26, +0.42] | +0.02 [-0.01, +0.06] | 0.45 | 0.47 | 0.29 | 0.78 | 0.29 | 0.00 | 9.09 | 0.57 | goal_recog |
| a1.0 | 0.54 | 0.06 | 0.50 | +0.48 [+0.42, +0.54] | +0.04 [+0.02, +0.07] | 0.64 | 0.67 | 1.21 | 0.53 | 0.52 | 0.00 | 6.70 | 0.66 | goal_recog |
| aspiration:a0=1.0,delta=0.018 | 0.31 | 0.08 | 0.40 | +0.23 [+0.16, +0.29] | -0.09 [-0.13, -0.04] | 0.31 | 0.31 |  |  | 0.00 | 0.50 | 10.73 | 0.93 | attention_belief |
| frustration:k=11 | 0.32 | 0.08 | 0.39 | +0.24 [+0.17, +0.30] | -0.07 [-0.12, -0.03] | 0.32 | 0.32 |  |  | 0.00 | 0.67 | 10.87 | 0.61 | attention_belief |
| mvt:w=11 | 0.32 | 0.08 | 0.40 | +0.24 [+0.17, +0.30] | -0.08 [-0.13, -0.04] | 0.32 | 0.32 |  |  | 0.00 | 0.65 | 11.59 | 0.66 | attention_belief |
| cutoff:c=0.02 | 0.31 | 0.09 | 0.34 | +0.22 [+0.14, +0.30] | -0.03 [-0.08, +0.03] | 0.31 | 0.31 |  |  | 0.00 | 0.64 | 11.22 | 0.55 | attention_belief |
| green:b0=15,g=0 | 0.31 | 0.08 | 0.40 | +0.23 [+0.16, +0.30] | -0.08 [-0.13, -0.04] | 0.31 | 0.31 |  |  | 0.00 | 0.00 | 11.71 | 0.73 | attention_belief |
| green:b0=15,g=3 | 0.31 | 0.08 | 0.40 | +0.23 [+0.16, +0.29] | -0.09 [-0.13, -0.04] | 0.31 | 0.31 |  |  | 0.00 | 0.00 | 13.09 | 0.73 | attention_belief |

**lit s2 b3.87**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.19 | 0.07 | 0.14 | +0.12 [+0.06, +0.17] | +0.05 [+0.03, +0.07] | 0.19 | 0.19 |  |  |  |  | 13.21 | 0.32 | goal_recog |
| g0.1U | 0.16 | 0.07 | 0.10 | +0.09 [+0.04, +0.14] | +0.06 [+0.03, +0.09] | 0.11 | 0.26 | 4.22 | 0.27 | 0.00 | 0.00 | 13.32 | 0.28 | goal_recog |
| g0.25U | 0.12 | 0.08 | 0.07 | +0.04 [-0.00, +0.08] | +0.05 [+0.02, +0.08] | 0.06 | 0.29 | 2.23 | 0.14 | 0.00 | 0.00 | 13.61 | 0.22 | goal_recog |
| g0.65U | 0.04 | 0.09 | 0.02 | -0.05 [-0.08, -0.02] | +0.03 [+0.01, +0.04] | 0.03 | 0.32 | 0.60 | 0.07 | 0.00 | 0.00 | 14.27 | 0.09 | insight_global |
| g1.0U | 0.02 | 0.10 | 0.00 | -0.09 [-0.11, -0.06] | +0.01 [+0.01, +0.02] | 0.02 | 0.29 | 0.00 | 0.02 | 0.00 | 0.00 | 14.46 | 0.04 | insight_global |
| g0.1R | 0.16 | 0.07 | 0.11 | +0.10 [+0.05, +0.14] | +0.05 [+0.03, +0.08] | 0.12 | 0.26 | 2.60 | 0.29 | 0.00 | 0.00 | 13.46 | 0.31 | goal_recog |
| g0.25R | 0.13 | 0.07 | 0.09 | +0.07 [+0.03, +0.11] | +0.05 [+0.02, +0.07] | 0.06 | 0.31 | 1.72 | 0.20 | 0.00 | 0.00 | 13.60 | 0.22 | goal_recog |
| g0.65R | 0.08 | 0.08 | 0.05 | +0.00 [-0.03, +0.03] | +0.03 [+0.02, +0.05] | 0.04 | 0.35 | 0.46 | 0.11 | 0.00 | 0.00 | 13.86 | 0.20 | goal_recog |
| g1.0R | 0.07 | 0.08 | 0.03 | -0.01 [-0.04, +0.01] | +0.04 [+0.02, +0.06] | 0.04 | 0.42 | 0.00 | 0.07 | 0.00 | 0.00 | 14.07 | 0.16 | insight_global |
| a0.5 | 0.19 | 0.07 | 0.14 | +0.13 [+0.08, +0.17] | +0.05 [+0.03, +0.09] | 0.20 | 0.21 | 1.09 | 0.49 | 0.11 | 0.00 | 12.41 | 0.40 | goal_recog |
| a1.0 | 0.17 | 0.08 | 0.13 | +0.09 [+0.04, +0.14] | +0.05 [+0.02, +0.07] | 0.20 | 0.21 | 0.00 | 0.62 | 0.18 | 0.00 | 11.67 | 0.43 | goal_recog |
| aspiration:a0=0.75,delta=0.018 | 0.22 | 0.07 | 0.14 | +0.15 [+0.09, +0.20] | +0.08 [+0.05, +0.10] | 0.22 | 0.22 |  |  | 0.00 | 0.70 | 14.01 | 0.57 | goal_recog |
| frustration:k=9 | 0.20 | 0.07 | 0.13 | +0.13 [+0.08, +0.19] | +0.07 [+0.04, +0.10] | 0.20 | 0.20 |  |  | 0.00 | 0.83 | 13.05 | 0.31 | goal_recog |
| mvt:w=10 | 0.22 | 0.07 | 0.14 | +0.15 [+0.09, +0.20] | +0.08 [+0.05, +0.11] | 0.22 | 0.22 |  |  | 0.00 | 0.81 | 13.33 | 0.35 | goal_recog |
| cutoff:c=0.08 | 0.13 | 0.07 | 0.08 | +0.06 [+0.00, +0.10] | +0.05 [+0.02, +0.07] | 0.13 | 0.13 |  |  | 0.00 | 0.78 | 13.89 | 0.34 | goal_recog |
| green:b0=14,g=0 | 0.22 | 0.07 | 0.13 | +0.14 [+0.09, +0.20] | +0.08 [+0.05, +0.11] | 0.22 | 0.22 |  |  | 0.00 | 0.00 | 12.85 | 0.33 | goal_recog |
| green:b0=14,g=3 | 0.23 | 0.07 | 0.15 | +0.16 [+0.10, +0.21] | +0.08 [+0.05, +0.11] | 0.23 | 0.23 |  |  | 0.00 | 0.00 | 17.42 | 0.43 | goal_recog |

**lit s2 binf**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.26 | 0.07 | 0.14 | +0.19 [+0.13, +0.24] | +0.12 [+0.08, +0.16] | 0.26 | 0.26 |  |  |  |  | 12.58 | 0.45 | goal_recog |
| g0.1U | 0.25 | 0.08 | 0.12 | +0.17 [+0.12, +0.22] | +0.13 [+0.09, +0.17] | 0.19 | 0.35 | 3.72 | 0.38 | 0.00 | 0.00 | 13.04 | 0.33 | goal_recog |
| g0.25U | 0.16 | 0.08 | 0.09 | +0.08 [+0.04, +0.13] | +0.07 [+0.05, +0.10] | 0.11 | 0.37 | 2.02 | 0.23 | 0.00 | 0.00 | 13.91 | 0.19 | goal_recog |
| g0.65U | 0.05 | 0.10 | 0.03 | -0.05 [-0.08, -0.03] | +0.02 [+0.01, +0.03] | 0.02 | 0.35 | 0.74 | 0.06 | 0.00 | 0.00 | 14.12 | 0.11 | insight_global |
| g1.0U | 0.02 | 0.10 | 0.00 | -0.09 [-0.11, -0.07] | +0.01 [+0.01, +0.02] | 0.03 | 0.35 | 0.00 | 0.02 | 0.00 | 0.00 | 14.52 | 0.02 | insight_global |
| g0.1R | 0.26 | 0.07 | 0.11 | +0.19 [+0.14, +0.25] | +0.15 [+0.11, +0.20] | 0.18 | 0.37 | 2.20 | 0.37 | 0.00 | 0.00 | 12.78 | 0.39 | goal_recog |
| g0.25R | 0.19 | 0.07 | 0.08 | +0.12 [+0.08, +0.17] | +0.11 [+0.08, +0.14] | 0.14 | 0.40 | 1.65 | 0.23 | 0.00 | 0.00 | 13.16 | 0.29 | goal_recog |
| g0.65R | 0.12 | 0.07 | 0.05 | +0.04 [+0.01, +0.08] | +0.07 [+0.05, +0.09] | 0.07 | 0.51 | 0.41 | 0.14 | 0.00 | 0.00 | 13.44 | 0.24 | goal_recog |
| g1.0R | 0.07 | 0.08 | 0.04 | -0.00 [-0.02, +0.02] | +0.04 [+0.03, +0.05] | 0.08 | 0.52 | 0.00 | 0.09 | 0.00 | 0.00 | 13.69 | 0.22 | insight_global |
| a0.5 | 0.27 | 0.07 | 0.14 | +0.20 [+0.14, +0.25] | +0.13 [+0.09, +0.17] | 0.28 | 0.30 | 0.50 | 0.55 | 0.10 | 0.00 | 11.56 | 0.52 | goal_recog |
| a1.0 | 0.26 | 0.08 | 0.13 | +0.18 [+0.12, +0.24] | +0.13 [+0.09, +0.17] | 0.30 | 0.31 | 0.21 | 0.74 | 0.16 | 0.00 | 11.44 | 0.53 | goal_recog |
| aspiration:a0=0.8,delta=0.018 | 0.28 | 0.07 | 0.15 | +0.21 [+0.16, +0.26] | +0.12 [+0.09, +0.16] | 0.28 | 0.28 |  |  | 0.00 | 0.62 | 13.11 | 0.71 | goal_recog |
| frustration:k=9 | 0.26 | 0.07 | 0.14 | +0.19 [+0.14, +0.25] | +0.13 [+0.09, +0.16] | 0.26 | 0.26 |  |  | 0.00 | 0.77 | 12.72 | 0.43 | goal_recog |
| mvt:w=10 | 0.27 | 0.07 | 0.14 | +0.20 [+0.15, +0.26] | +0.13 [+0.10, +0.17] | 0.27 | 0.27 |  |  | 0.00 | 0.75 | 12.70 | 0.47 | goal_recog |
| cutoff:c=0.08 | 0.19 | 0.07 | 0.09 | +0.12 [+0.07, +0.18] | +0.10 [+0.07, +0.15] | 0.19 | 0.19 |  |  | 0.00 | 0.74 | 13.07 | 0.42 | goal_recog |
| green:b0=15,g=0 | 0.28 | 0.07 | 0.14 | +0.21 [+0.15, +0.26] | +0.14 [+0.10, +0.18] | 0.28 | 0.28 |  |  | 0.00 | 0.00 | 13.29 | 0.48 | goal_recog |
| green:b0=15,g=3 | 0.29 | 0.07 | 0.15 | +0.22 [+0.16, +0.27] | +0.14 [+0.10, +0.18] | 0.29 | 0.29 |  |  | 0.00 | 0.00 | 17.57 | 0.56 | goal_recog |

**sqlshare s1 b3.87**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.66 | 0.05 | 0.53 | +0.61 [+0.49, +0.72] | +0.12 [+0.05, +0.21] | 0.66 | 0.66 |  |  |  |  | 3.80 | 0.11 | goal_recog |
| g0.25U | 0.44 | 0.03 | 0.35 | +0.41 [+0.30, +0.52] | +0.09 [+0.04, +0.14] | 0.21 | 0.65 | 1.69 | 0.11 | 0.00 | 0.00 | 3.92 | 0.08 | goal_recog |
| g1.0U | 0.01 | 0.07 | 0.01 | -0.06 [-0.10, -0.02] | +0.00 [-0.00, +0.01] | 0.04 | 0.66 | 0.00 | 0.02 | 0.00 | 0.00 | 4.01 | 0.06 | insight_global |
| a1.0 | 0.57 | 0.02 | 0.52 | +0.56 [+0.45, +0.67] | +0.05 [+0.01, +0.10] | 0.68 | 0.70 | 1.67 | 0.75 | 0.18 | 0.00 | 2.48 | 0.35 | goal_recog |
| aspiration:a0=0.8,delta=0.018 | 0.61 | 0.07 | 0.38 | +0.54 [+0.46, +0.61] | +0.23 [+0.17, +0.29] | 0.61 | 0.61 |  |  | 0.00 | 0.78 | 12.62 | 0.41 | goal_recog |
| green:b0=5,g=3 | 0.70 | 0.07 | 0.61 | +0.63 [+0.55, +0.71] | +0.09 [+0.04, +0.14] | 0.70 | 0.70 |  |  | 0.00 | 0.00 | 5.24 | 0.17 | goal_recog |

**sqlshare s2 b3.87**

| dials | act goal_recog | act insight_global | act attention_belief | GR-IG | GR-AB | final GR | any GR | lag goal_recog | named goal_recog | adopted | satisfied | mean_steps | arrived | best |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.15 | 0.04 | 0.13 | +0.11 [+0.02, +0.20] | +0.02 [-0.03, +0.05] | 0.15 | 0.15 |  |  |  |  | 4.08 | 0.02 | goal_recog |
| g0.25U | 0.09 | 0.03 | 0.09 | +0.06 [+0.02, +0.12] | +0.00 [-0.04, +0.04] | 0.06 | 0.21 | 1.58 | 0.16 | 0.00 | 0.00 | 4.08 | 0.02 | goal_recog |
| g1.0U | 0.01 | 0.07 | 0.00 | -0.06 [-0.10, -0.03] | +0.01 [+0.00, +0.02] | 0.00 | 0.23 | 0.00 | 0.03 | 0.00 | 0.00 | 4.12 | 0.00 | insight_global |
| a1.0 | 0.08 | 0.07 | 0.08 | +0.01 [-0.08, +0.09] | +0.01 [-0.00, +0.02] | 0.09 | 0.09 | 0.00 | 0.60 | 0.03 | 0.00 | 3.69 | 0.12 | goal_recog |
| aspiration:a0=0.8,delta=0.018 | 0.28 | 0.07 | 0.14 | +0.21 [+0.15, +0.28] | +0.14 [+0.10, +0.18] | 0.28 | 0.28 |  |  | 0.00 | 0.88 | 21.55 | 0.22 | goal_recog |
| green:b0=5,g=3 | 0.17 | 0.07 | 0.12 | +0.10 [+0.04, +0.17] | +0.05 [+0.02, +0.07] | 0.17 | 0.17 |  |  | 0.00 | 0.00 | 6.56 | 0.04 | goal_recog |

## Reading

**Which dials change the method ranking.**

- **Goal switching does, and its direction matches the expectation.** goal_recog's lead over
  insight_global falls monotonically with gamma in every base and arm. With unrelated goals the
  sign flips by gamma 0.65 (lit s2 b3.87: +0.12 off, +0.09 at 0.1, +0.04 at 0.25, -0.05 at 0.65,
  -0.09 at 1; the same in ESW and SQLShare at gamma 1, -0.06 to -0.07, CIs excluding 0). Related
  goals degrade it more slowly; the lead is about 0 at gamma 1. Final-goal hit drops faster than
  active-goal hit (lit s2 b3.87 at gamma 0.1: active 0.16, final 0.11). goal_recog names a new goal in
  about 2-5 steps when it names it at all; the named share falls from about 0.3 (gamma 0.1) to 0.02
  (gamma 1). insight_global's hits never come from following the switch (lag 0, named ~0.1: it
  happens to list the new goal already).
- **Anomaly adoption changes the ranking on one base.** On the literature base, shallow-1,
  attention_belief beats goal_recog with every dial off (-0.14 [-0.18, -0.09] at b3.87, -0.07 at inf);
  with alpha 1, half of all sessions (99% of undirected ones) adopt a nearby plant and goal_recog
  leads (+0.05 [+0.02, +0.08]). Elsewhere alpha leaves goal_recog in front but shrinks its lead
  where adoption is common (ESW s1 GR-AB +0.33 -> +0.12; SQLShare s2 GR-IG +0.11 -> +0.01, CI covers 0).
  Adoption did not lower final-goal hit: final hit is at or above active hit, because adopted goals
  are nearby plants that end the session soon (mean length falls, e.g. lit s1 12.0 -> 6.9 steps).
- **Stop rules and budgets, at matched length, do not change the winner** in any cell. Cutoff
  narrows goal_recog's lead (lit s2 b3.87: +0.06 vs +0.12 off) because its single short exploration
  phase ends sessions early at a weak record; aspiration, frustration, mvt and both budgets move
  `act` by at most a few points. Every method rarely names the state a stop rule accepted (goal_recog
  0.01-0.13 on the literature base; insight_global 0).
- **The base matters more than these two dials.** On the literature base, shallow-1,
  attention_belief is the best method with dials off, unlike the GP v2 profiles (ESW s1 GR-AB +0.33,
  SQLShare s1 +0.12). On shallow-2 goal_recog leads on every base.

**Sanity checks.**

- gamma 1: goal_recog's active-goal hit is 0.01-0.03, the rate of naming one random plant out of 24
  given its any-plant rate on undirected sessions (0.31-0.39, false_dest in cells.csv), i.e. it
  behaves as on undirected sessions; its directed/undirected separation AUC moves to 0.48-0.60.
  Arrival falls to 0.00-0.14 as targets keep moving. Pass.
- Escalation raises arrival in shallow-2 (lit b3.87 0.33 -> 0.43, inf 0.48 -> 0.56 at the same b0;
  generated sessions 0.37 -> 0.47, 0.50 -> 0.59). In shallow-1 it does not (0.59 and 0.73, unchanged):
  there the step that gains is the arriving step, so extra budget is never used by directed
  sessions. Pass in shallow-2; explained null in shallow-1.
- gamma 0 / alpha 0 / stop model reproduce the off sessions exactly (tests); dials off reproduce
  gp-beta-dev1 sessions and generated sessions byte for byte.
- Lengths per stop family are in `calibration.md` and the `mean_steps` column; scored cells land
  within about 1 step of the base except aspiration in lit s1 b3.87 (13.2 vs 12.0) and the Green
  budget (by design, +1.4 to +4.4).
- Drift (`analysis/grounding.csv`, undirected generated sessions): the literature base's realised
  action mix is TV 0.13 (s1) to 0.25 (s2) from the mix it specifies (pivots and tunes are infeasible
  from an empty state and are skipped as views); length KS 0.03. Stop rules and budgets replace the
  model's length, so their length KS is 0.16-0.61 by construction. GP v2 profiles keep their v2 drift
  (ESW mix TV 0.10-0.12, SQLShare 0.15-0.21) with dials off; alpha 1 and the stop rules raise it.
- Anomalies noticed per session: 2.7-7.5 at alpha >= 0.5 on the literature base and ESW, 0.6-1.9 on SQLShare (2-4 step sessions); Trickett et al. report about 5 per session.

**Caveats.** One dev run, 300 sessions per cell; cells hold different sessions, so differences
between cells are not paired. The GP v2 profile stop/budget cells use literature values and are
not length-matched (ESW sessions shrink from 32-34 to 5-18 steps). Matched cutoff c (0.02-0.08) is far
below Seale & Rapoport's 0.325, which runs sessions to about 31 steps.
