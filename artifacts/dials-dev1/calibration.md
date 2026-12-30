# Length matching of stop rules and fixed budgets (dev seeds 0-9)

Generated sessions only (`process_sim generate --preset literature-base`, 60 per seed, seeds 0-9,
directed share 0.5, infeasible actions skipped, cap 60); `calibration_grid.csv` has every grid
point (mean and median steps, directed arrival, satisfied share). Each family has one free
parameter, chosen so that the mean session length (all sessions) is closest to the literature base
(stop `model`) in that arm and beta. Aspiration keeps Sang et al.'s slope delta 0.018 and moves a0;
the fixed budget is g 0 and the Green budget adds g 3 to the same b0.

| arm, beta | base mean steps | aspiration a0 (mean) | frustration k | mvt w | cutoff c | budget b0 (fixed / green mean) |
|---|---|---|---|---|---|---|
| shallow-2, 3.87 | 13.52 | 0.75 (13.63) | 9 (13.35) | 10 (13.24) | 0.08 (14.31) | 14 (13.12 / 17.44) |
| shallow-2, inf | 13.06 | 0.80 (13.00) | 9 (12.96) | 10 (12.87) | 0.08 (13.56) | 15 (13.40 / 17.70) |
| shallow-1, 3.87 | 11.90 | 1.00 (12.03) | 11 (11.61) | 11 (11.82) | 0.02 (12.05) | 15 (12.12 / 13.78) |
| shallow-1, inf | 11.76 | 1.00 (11.25) | 11 (11.43) | 11 (11.69) | 0.02 (11.39) | 15 (11.93 / 13.61) |

Against the literature values: Sang's a0 0.8 matches shallow-2 (13.0-14.4 steps) but in shallow-1
it stops too early (6.6-7.4 steps; sessions start one predicate from their target, so g is high
at once). Seale & Rapoport's c 0.325 explores about 20 of 60 steps and gives about 31 steps;
matching needs c 0.02-0.08 (one to four exploration steps). The cutoff grid is coarse because the
exploration phase is a whole number of steps (c x 60). Frustration and MVT stop after about k or w
steps, because gains (a new best Jaccard) are rare under these analysts. The GP v2 profile cells
(ESW, SQLShare) use the literature values (a0 0.8, delta 0.018; Green b0 5, g 3), not matched.
