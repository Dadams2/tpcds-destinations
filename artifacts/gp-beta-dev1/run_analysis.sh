#!/bin/bash
# Analysis of the rationality dev grid: the beta cells, with gp-v2-dev2's share-0.5 cells as the label-following
# reference (the two blabel cells here reproduce them exactly), and the generated sessions' drift.
cd "$(dirname "$0")/../.."
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
OUT=artifacts/gp-beta-dev1
.venv/bin/python -m tpcds_destinations.gp_eval \
  --cells $(ls -d $OUT/cells/*_b0 $OUT/cells/*_b1 $OUT/cells/*_b3.87 $OUT/cells/*_binf) artifacts/gp-v2-dev2/cells/*_0.5 \
  --generated $OUT/generated --real-steps $QA/artifacts/exploration-logs-v2/steps.parquet --output $OUT/analysis
