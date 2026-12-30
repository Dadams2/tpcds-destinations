#!/bin/bash
# One GP benchmark cell with a rationality: run_cell.sh OUT PROFILE ARM SHARE N BETA SEEDS...
# BETA 'label' runs without --process-rationality (GP v2's label-following analyst).
# Realisation as GP v2 dev2: infeasible actions skipped, per-profile step caps.
set -e
out=$1 profile=$2 arm=$3 share=$4 n=$5 beta=$6; shift 6
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
cap=$(.venv/bin/python -c "from tpcds_destinations.process_sim import STEP_CAP; print(STEP_CAP['$profile'])")
rat=""; [ "$beta" != label ] && rat="--process-rationality $beta"
.venv/bin/python -m tpcds_destinations.run --output "$out" --seeds "$@" --families GP --sharing unique --rankers \
  --methods goal_recog insight_generic insight_global current predicate_relax attention_belief random \
  --process-fits profiles/process-model-v1 profiles/process-model-v2-length-lognormal \
  --process-profile "$profile" --process-arm "$arm" --process-share "$share" --process-n "$n" \
  --process-depths profiles/directed-v1/directed.json --workers ${WORKERS:-24} \
  --process-max-steps $cap --process-infeasible skip $rat ${PREREG:+--prereg $PREREG}
