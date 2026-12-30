# TPC-DS destination benchmark: pre-registration

Drafted 2026-10-12 and frozen 2026-10-13. These rules are fixed before any held-out run (seeds 100–109). Methods may change on dev seeds 0–9 only. This file must be committed before the held-out run starts.

## Held-out protocol (frozen)

- **Code:** repo `tpcds-destinations` at commit `966141f`.
  - Python dependencies are pinned: DuckDB 1.2.2, NumPy 2.2.5, pandas 2.2.3.
  - The v2 rankers come from `query-data-predictor` at commit `5f6be44`.
- **Run once, with the same settings as dev run `dev2`:**

  ```sh
  PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
    .venv/bin/python -m tpcds_destinations.run --output artifacts/tpcds-dest-heldout1 --sf 1 \
    --seeds 100 101 102 103 104 105 106 107 108 109 --betas 0 1 2 3 3.87 4 6 inf \
    --p-back 0.35 --p-typo 0.04 --workers 63
  ```

- **Decisions:** the rule outcomes below are read from that run's `summary.md` with no changes to methods or parameters.
- **Exploratory, not decided on:**
  - the context-oracle check;
  - null-session spurious hits;
  - curves against realised directedness.

## Changes made on dev seeds before freezing

These changes do not alter the rules.

- The history-free miner now ranks by WRAcc, and tails are limited to the top three thresholds. This was fixed on the smoke run.
- Contexts are disjoint (the overlap limit is 0), and the context draw allows more attempts.
- The method backend is now an in-memory column store and scoring uses bitmaps. These are the same queries, made faster.
- The summary bug is fixed: null sessions had been counted as arriving because pandas read the label `null` as NaN. The rule slice was unaffected.

## What it tests

Search given a trajectory model. Destinations are planted into TPC-DS data that DuckDB generates in process (`CALL dsdgen`). Simulated analysts approach the destinations with goal-directedness β.

It does **not** test how real analysts behave. The REACT-IDA calibration is the only anchor to real behaviour.

## Data

- **Fact view:** `store_sales` denormalised against item, date, store, customer, customer_address, customer_demographics and household_demographics, plus income_band through household_demographics (a snowflake hop).
- **Attributes:** 23 categorical, 4 numeric.
- **Scale:** SF1 (2.88M rows) for dev and held-out runs.
- **Plants:** 24 per database, 6 of each kind: structural, distributional, compositional and join-only (income band).
  - Plants live in disjoint two-predicate contexts and edit only fact rows (foreign keys or net profit).
  - Each plant must be the strongest pattern of its kind in its context. This is checked after all plants are in place.
- **Vocabulary:** values and rounded quantile thresholds fixed from the unplanted data.

## Simulator

- **G1 (Boltzmann).** β ∈ {0, 1, 2, 3, 4, 6, ∞}, plus β̂.
- **G2 (Markov → oracle).** τ = 10.
- **Noise:** back and typo moves at the REACT-IDA rates. A back move happens in 35% of steps (REACT: 858 of 2,459 actions return to an earlier display). A typo happens in 4% of steps (REACT: 101 of 2,459 actions are filters with an empty result).
- **Session length:** at most 40 steps.
- **β̂ on REACT-IDA:** 3.87, 95% CI 3.70–4.04 (`query-data-predictor/artifacts/react-ida-calibration-v1/`). The REACT-IDA action space has about 560 alternatives per step; the TPC-DS one has about 500.
- **Sharing conditions:**
  - `unique`: every plant is pursued once per block, plus 4 null sessions;
  - `shared`: plants are drawn from a Zipf distribution with exponent 1.1.

## Metrics

- **Primary:** hit@5. A method returns up to 5 descriptions; a hit is Jaccard ≥ 0.5 with the target's rows over the whole table. Values are averaged within a session, then across sessions.
- **Secondary:**
  - j@1;
  - panel P@10, a v2-style panel shared with the in-result rankers;
  - unseen recall at the last prefix;
  - queries issued and seconds per call;
  - arrival rate and realised directedness (the share of filter and relax moves that reduce distance).

## Decision rules

The primary slice is `unique` sharing, at least 2 steps before arrival, with at least 1 action observed. The rules are evaluated per generator setting.

1. **Signal.** The best trajectory method (`insight_context`, `predicate_relax`, `attention_belief`, `implicit_labels`) beats the best reference method (`current`, `crowd`, `insight_global`) by ≥ 0.10 hit@5, with paired Wilcoxon p < .05 over sessions.
   - The headline settings are G2 and G1 at β̂. The other β values give the curve.
2. **Headroom.** The best of `attention_belief` and `implicit_labels` beats `predicate_relax` by ≥ 0.05. Otherwise the search machinery is not justified over the heuristic.
3. **Continuity.** The panel P@10 ordering of the v2 in-result rankers (MDI, Competing Models, value profile, predicate match, recurrence, frequency, random) on G2 is reported next to their v2 ordering. It is not a pass/fail rule.

## Known limitations, stated before results

- **The simulator's distance is the one the trajectory methods implicitly exploit**: refining toward attributes the analyst touched. Results at high β partly measure that match.
- **`insight_global` is told which attributes the planter uses** for contexts and patterns, which makes it a generous history-free baseline.
  - It ranks (context, pattern) triples by WRAcc.
  - Its first version used a support-light score. In the smoke run it ranked tiny (state, month) contexts first, contexts dominated by a few customers, and it found no plants. It was fixed on the smoke run, before any dev run.
- **The v2 rankers run only on G2,** because of cost (MDI takes about 13 s per prefix with 27 columns).
- **Out-of-trajectory recall is reported only at the last prefix,** and is not split by join depth.
