#!/bin/bash
# Analysis of the dev run: gp_eval over every cell and the generated sessions, then the summary tables.
cd "$(dirname "$0")/../.."
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
OUT=artifacts/dials-profiles-dev1
.venv/bin/python -m tpcds_destinations.gp_eval --cells $OUT/cells/*/ --generated $OUT/generated \
  --real-steps $QA/artifacts/exploration-logs-v2/steps.parquet --output $OUT/analysis > $OUT/analysis.log 2>&1
.venv/bin/python $OUT/summarize.py $OUT/analysis > /dev/null
