#!/bin/bash
# Analysis of the dials dev sweep: gp_eval over every cell and the generated sessions, then summary tables.
cd "$(dirname "$0")/../.."
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
OUT=artifacts/dials-dev2
.venv/bin/python -m tpcds_destinations.gp_eval --cells $OUT/cells/*/ --generated $OUT/generated \
  --real-steps $QA/artifacts/exploration-logs-v2/steps.parquet --output $OUT/analysis
.venv/bin/python $OUT/summarize.py $OUT/analysis > /dev/null
