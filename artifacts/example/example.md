# Running example: one generated session

Session `18` of dev seed 2 (file `s2_GP_bnan_unique_18.json` in a `run.py` cell): literature base model, beta = 3.87, arm shallow-2 (the analyst starts with no filter and the destination is two predicates away), directed, every dial off. It is a real session of the generator, rebuilt with the generator's classes and seed parts; the script checks that it equals the session `process_sim.gp_block` returns (`matches_gp_block: true`).

Picked by hand among the 11 sessions of dev seeds 0-3 that are directed, arrive in 5-7 steps and contain a non-progress step (`--scan --seeds 0 1 2 3` lists them), for a categorical pattern and a mix of step kinds. No criterion was relaxed.

Regenerate (from the `tpcds-destinations` checkout; the script compares with the files here and never overwrites them):

```sh
PYTHONPATH=src:../query-data-predictor/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl .venv/bin/python artifacts/example/example_session.py --seed 2 --session 18
```

Database: `data/tpcds_shallow/sf1_seed2_0b6c4e6a94` (`facts.parquet` sha256 `1f412552735975e7...`), 2,880,404 rows. The denormalised view is called `facts` in the code.

## The destination (plant)

Plant `p09`, kind `structural`.

| | predicate | in words |
|---|---|---|
| context | `i_class = 'monitors'` | item class = monitors |
| pattern | `cd_education_status = 'Advanced Degree'` | education = Advanced Degree |

- Context rows: 19,662; destination rows (context AND pattern): 9,568.
- Pattern rate inside the context 0.4866, overall 0.1390: lift 3.50 (manifest `context_rate` / `baseline_rate`).
- Planter's oracle rank of the pattern in its context: 1 when planted, 1 on the final data.
- Scorer's significance test (`Scorer.valid`: lift >= 1.5 and one-sided binomial p < 1e-3): lift 3.50, p below 1e-300 (0 in floating point), valid = true.

The destination:

```sql
SELECT * FROM facts WHERE cd_education_status = 'Advanced Degree' AND i_class = 'monitors'
```

`SELECT COUNT(*) FROM facts WHERE cd_education_status = 'Advanced Degree' AND i_class = 'monitors'` returns **9,568**.

What an analyst would run to see the pattern:

```sql
SELECT 'inside the context' AS scope, COUNT(*) AS n_rows,
       SUM(CASE WHEN cd_education_status = 'Advanced Degree' THEN 1 ELSE 0 END) AS pattern_rows,
       AVG(CASE WHEN cd_education_status = 'Advanced Degree' THEN 1.0 ELSE 0.0 END) AS pattern_share
FROM facts WHERE i_class = 'monitors'
UNION ALL
SELECT 'all rows', COUNT(*), SUM(CASE WHEN cd_education_status = 'Advanced Degree' THEN 1 ELSE 0 END),
       AVG(CASE WHEN cd_education_status = 'Advanced Degree' THEN 1.0 ELSE 0.0 END)
FROM facts
ORDER BY scope DESC
```

| scope | rows | pattern rows | pattern share |
|---|---|---|---|
| inside the context | 19,662 | 9,568 | 0.4866 |
| all rows | 2,880,404 | 400,324 | 0.1390 |

The pattern value holds 48.7% of the context's rows and 13.9% of all rows.

The same thing as a breakdown of the context:

```sql
SELECT cd_education_status, COUNT(*) AS n_rows,
       COUNT(*) * 1.0 / SUM(COUNT(*)) OVER () AS share_in_context,
       (SELECT COUNT(*) FROM facts g WHERE g.cd_education_status IS NOT DISTINCT FROM f.cd_education_status) * 1.0
         / (SELECT COUNT(*) FROM facts) AS share_overall
FROM facts f WHERE i_class = 'monitors'
GROUP BY cd_education_status ORDER BY n_rows DESC
```

| cd_education_status | rows | share in context | share overall |
|---|---|---|---|
| Advanced Degree | 9,568 | 0.4866 | 0.1390 |
| 2 yr Degree | 1,562 | 0.0794 | 0.1343 |
| 4 yr Degree | 1,556 | 0.0791 | 0.1367 |
| Unknown | 1,555 | 0.0791 | 0.1350 |
| College | 1,535 | 0.0781 | 0.1367 |
| Primary | 1,515 | 0.0771 | 0.1368 |
| Secondary | 1,494 | 0.0760 | 0.1366 |
| NULL | 877 | 0.0446 | 0.0449 |

## The session

The analyst is a **theorist** (the model has one mode per strategy). Its action mix: pivot 0.336, add 0.190, view 0.117, drop 0.103, backtrack 0.100, group 0.086, tune 0.024, switch 0.023, jump 0.020. The drawn session length was 26 steps counting the start; the session ended earlier, on arrival at step 5.

At each step the model draws an action kind. If no concrete move of that kind exists in the current state, the kind is drawn again among the others. Among the concrete moves of the kind, the analyst takes move m with probability proportional to exp(-3.87 x delta(m)), where delta is the change in distance to the destination. Distance counts the destination's predicates that are missing (half if the display is grouped by that attribute) plus the predicates that do not belong to it.

| step | kind | moves | chosen move | delta | p | state after | rows | distance | Jaccard | arrived |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | start | | | | | (no filter) | 2,880,404 | 2 | 0.003 | |
| 1 | add (drawn drop, backtrack: no such move) | 414 | add education = Advanced Degree | -1 | 0.459 | education = Advanced Degree | 400,324 | 1 | 0.024 |  |
| 2 | pivot | 6 | change education = Advanced Degree to education = College | +2 | 0.167 | education = College | 393,798 | 3 | 0.000 |  |
| 3 | add | 407 | add item class = monitors | -1 | 0.850 | education = College AND item class = monitors | 1,535 | 2 | 0.000 |  |
| 4 | group | 24 | group by sales price | +0 | 0.042 | education = College AND item class = monitors; grouped by sales price | 1,535 | 2 | 0.000 |  |
| 5 | pivot | 104 | change education = College to education = Advanced Degree | -2 | 0.998 | education = Advanced Degree AND item class = monitors | 9,568 | 0 | 1.000 | yes |

Arrival: distance (ignoring grouping) <= 1 and row Jaccard with the destination >= 0.9. It fires at step 5 (Jaccard 1.000). Looks and backtracks (group, view, backtrack): 4 (group). Steps that moved away from the destination: 2 (pivot, +2).

## The choice at each step

`moves` are the distinct concrete moves of the drawn kind; the alternatives are the first other move at each delta, best first (at most three).

**Step 1: add** (the model drew drop, backtrack first; no such move exists here), 414 moves, distance before 2.

| | move | delta | p |
|---|---|---|---|
| chosen | add education = Advanced Degree | -1 | 0.459 |
| alternative | add item class = monitors | -1 | 0.459 |
| alternative | add customer's birth month = 1 | +1 | 2.0e-04 |

All moves of this kind by delta: delta -1: 2 moves, total p 0.918; delta +1: 412 moves, total p 0.082.

**Step 2: pivot**, 6 moves, distance before 1.

| | move | delta | p |
|---|---|---|---|
| chosen | change education = Advanced Degree to education = College | +2 | 0.167 |
| alternative | change education = Advanced Degree to education = 2 yr Degree | +2 | 0.167 |

All moves of this kind by delta: delta +2: 6 moves, total p 1.000.

**Step 3: add**, 407 moves, distance before 3.

| | move | delta | p |
|---|---|---|---|
| chosen | add item class = monitors | -1 | 0.850 |
| alternative | add customer's birth month = 1 | +1 | 3.7e-04 |

All moves of this kind by delta: delta -1: 1 move, total p 0.850; delta +1: 406 moves, total p 0.150.

**Step 4: group**, 24 moves, distance before 2.

| | move | delta | p |
|---|---|---|---|
| chosen | group by sales price | +0 | 0.042 |
| alternative | group by customer's birth month | +0 | 0.042 |

All moves of this kind by delta: delta +0: 24 moves, total p 1.000.

**Step 5: pivot**, 104 moves, distance before 2.

| | move | delta | p |
|---|---|---|---|
| chosen | change education = College to education = Advanced Degree | -2 | 0.998 |
| alternative | change education = College to education = 2 yr Degree | +0 | 4.3e-04 |
| alternative | change item class = monitors to item class = accent | +2 | 1.9e-07 |

All moves of this kind by delta: delta -2: 1 move, total p 0.998; delta +0: 5 moves, total p 0.002; delta +2: 98 moves, total p 1.9e-05.

