#!/bin/bash
# One GP v2 benchmark cell: run_cell.sh OUT PROFILE ARM SHARE N SEEDS...
# Held-out seeds need PREREG=<frozen pre-registration>. MAXSTEPS and INFEASIBLE set the GP v2 realisation.
set -e
out=$1 profile=$2 arm=$3 share=$4 n=$5; shift 5
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
.venv/bin/python -m tpcds_destinations.run --output "$out" --seeds "$@" --families GP --sharing unique --rankers \
  --methods goal_recog insight_generic insight_global current predicate_relax attention_belief random \
  --process-fits profiles/process-model-v1 profiles/process-model-v2-length-lognormal \
  --process-profile "$profile" --process-arm "$arm" --process-share "$share" --process-n "$n" \
  --process-depths profiles/directed-v1/directed.json --workers ${WORKERS:-60} ${PREREG:+--prereg $PREREG} ${MAXSTEPS:+--process-max-steps $MAXSTEPS} ${INFEASIBLE:+--process-infeasible $INFEASIBLE}
