# Length matching of stop rules and fixed budgets, dials-dev2 (dev seeds 0-9)

As dials-dev1 (`../dials-dev1/calibration.md`), but on the literature base with infeasible actions
redrawn among feasible kinds (`--process-infeasible feasible`). Generated sessions only (60 per
seed, seeds 0-9, directed share 0.5, cap 60); every grid point is in `calibration_grid.csv`.
Aspiration keeps delta 0.018 (Sang et al.) and moves a0.

| arm, beta | base mean steps | aspiration a0 | frustration k | mvt w | cutoff c | budget b0 (fixed; green adds g 3) |
|---|---|---|---|---|---|---|
| shallow-2, 3.87 | 12.96 | 0.90 (12.73) | 9 (13.27) | 10 (12.69) | 0.06 (12.56) | 15 (13.28) |
| shallow-2, inf | 12.38 | 0.95 (12.15) | 9 (12.86) | 10 (12.17) | 0.06 (11.62) | 14 (12.09) |
| shallow-1, 3.87 | 11.90 | 1.00 (11.01) | 11 (11.51) | 11 (11.73) | 0.02 (10.22) | 15 (11.95) |
| shallow-1, inf | 11.59 | 1.05 (12.21) | 11 (11.30) | 11 (11.50) | 0.04 (13.04) | 15 (11.67) |

Literature-value arm (run as well, not matched): aspiration a0 0.8, delta 0.018 (Sang et al. 2020);
cutoff c 0.325 (Seale & Rapoport 1997); frustration k 5 and mvt w 3 (design-choice defaults: the
literature gives the rules, not these parameters); Green's rule b0 5, g 3 (Payne et al. 2007 at 6 s
per step). Their mean lengths on this grid: aspiration 6.1-11.5, frustration 5.2-7.5, mvt 4.4-4.8,
cutoff 28.8-30.9 steps, against 11.6-13.0 for the base.
