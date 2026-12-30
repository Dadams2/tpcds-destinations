# TPC-DS benchmark, baselines phase: pre-registration

Frozen 2026-10-13, before any run on seeds 110–119. The method roster is in `method-roster.md`. This phase follows `tpcds-benchmark-prereg.md`, whose held-out seeds 100–109 have already been used once, so this phase gets fresh seeds.

## Frozen protocol

- **Code:** `tpcds-destinations` commit `2bf1c1e`.
  - Pinned: DuckDB 1.2.2, NumPy 2.2.5, pandas 2.2.3, scikit-learn 1.6.1, pysubgroup 0.9.0, torch 2.7.1.
  - The v2 rankers come from `query-data-predictor` `5f6be44`.
- **Sequence models:** `tpcds-destinations/artifacts/seqmodels-v1`, trained on databases 200–209 and not retrained.
- **Data:** SF1, seeds 110–119, default plant strength.
- **Sweep:** the same settings as dev run `dev3`.

  ```sh
  PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m tpcds_destinations.run \
    --output artifacts/tpcds-dest-heldout2 --sf 1 --seeds 110 111 112 113 114 115 116 117 118 119 \
    --betas 0 1 2 3 3.87 4 6 inf --p-back 0.35 --p-typo 0.04 --workers 63 --models-dir artifacts/seqmodels-v1
  ```

- **LLM subsample:** the same command with `--output artifacts/tpcds-dest-heldout2-llm --rankers --methods llm_log llm_goal --llm-cmd "claude -p --model claude-haiku-5-5" --llm-only --workers 32`. Then `--resummarize --include artifacts/tpcds-dest-heldout2-llm`.
- **Elicitation with anchoring:** seeds 110–112, settings G1 at β̂ and G2, methods `goal_recog`, `attention_belief`, `insight_context`, `insight_generic`. Coverage is 0.25 and 0.5, and anchoring is 0 and 0.2. Thresholds are taken from the dev run (`--dev-run artifacts/tpcds-dest-dev3`).
- **Ground rules:**
  - Everything is run once.
  - No method or parameter changes after this file is committed.
  - Numbers are read from the run's summary files.

## Hypotheses and decision rules

**Slice:** `unique` sessions, at least 2 steps before arrival, at least 1 action observed. hit@5 is averaged within a session, then across sessions. Tests are paired Wilcoxon signed-rank over sessions.

The comparison method is named in advance (`goal_recog`, with β̂ = 3.87) and is not the best of several. The reference is `insight_generic`, the history-free miner with no knowledge of the planter.

| # | Hypothesis | Rule | Dev result (seeds 0–9) |
|---|---|---|---|
| H1 | Trajectory-conditioned goal recognition beats history-free mining for directed analysts | G1 at β̂: `goal_recog` − `insight_generic` ≥ 0.10 and p < .05 | 0.40 vs 0.13 (p ≈ 6e-15) |
| H2 | It also does so when analysts drift before converging | G2: same rule | 0.16 vs 0.13. **Expected to fail** |
| H3 | Its confidence is usable for abstention | Selective hit@5 at 50% coverage, pooled over all settings: `goal_recog` − `insight_generic` ≥ 0.10 | 0.64 vs 0.12 |
| H4 | The gain survives at the directedness measured on REACT-IDA | G1 sessions with realised directedness in [0.2, 0.4): `goal_recog` − `insight_generic` ≥ 0.05 | 0.23 vs 0.11 |
| H5 | Reading the action log with an LLM is not a substitute | LLM subsample, G1 at β̂: `llm_log` − `insight_generic` < 0.10 (pass means "no substitute") | 0.13 vs 0.08 on the subsample |

**Continuity.** The v1 rule (best trajectory method against the best reference method, per setting) is also reported. Unlike H1, it chooses the best of several methods.

## Reported but not decided on

- **The full roster at every slice:** 1 step, 2 steps, 3+ steps; fraction observed; directedness bins.
- **Ceilings:** `goal_recog_matched`, `llm_goal`, and the same-family sequence models.
- **Abstention and steering:**
  - candidate classes (target / valid non-target / invalid);
  - null false-destination rates at matched coverage;
  - post-hoc elicitation;
  - elicitation with anchoring (steering harm).
- **Cross-family against same-family sequence models,** as a check for overfitting to the simulator.

## Known before freezing (from dev)

- **Proposal plus selection.** `goal_recog`'s candidate goals come partly from the history-free generic miner, whose top 100 includes many plants. Its gain is selecting among proposals with the trajectory likelihood.
- **Ablation (dev seeds 0–2, G1 at β̂, ≥ 2 steps):**

  | Candidate goals used | hit@5 |
  |---|---|
  | all sources | 0.37 |
  | without other sessions' endpoints | 0.38 |
  | refinements of visited states only | 0.30 |
  | miner list only | 0.34 |

  The gain does not depend on the crowd or on the miner list alone.
- **Plant strength.** With weak plants (dev seeds 0–4), history-free miners fall to 0.00–0.06, while `goal_recog` keeps 0.30 at ≥ 2 steps (G1 at β̂).
- **Mis-specified against matched.** `goal_recog` (β̂) performs within about 0.03 of the matched oracle at every β.
- **A limit that applies to every method.** None infers the context well for G2-like analysts, who drift before converging.
