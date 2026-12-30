#!/bin/bash
# One dials dev cell (seeds 0-9 only): run_cell.sh OUT BASE ARM BETA [dial flags...]
# BASE: lit (presets/literature-base) or a GP v2 profile (esw, sqlshare: frozen per-source fits, as gp-beta-dev1).
# dials-dev2: 30 sessions per block, directed share 0.5, infeasible actions redrawn among feasible kinds
# (--process-infeasible feasible, the literature base's realisation; DIALS.md).
set -e
out=$1 base=$2 arm=$3 beta=$4; shift 4
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
if [ "$base" = lit ]; then
  src="--process-preset literature-base"
else
  cap=$(.venv/bin/python -c "from tpcds_destinations.process_sim import STEP_CAP; print(STEP_CAP['$base'])")
  src="--process-fits profiles/process-model-v1 profiles/process-model-v2-length-lognormal --process-profile $base --process-depths profiles/directed-v1/directed.json --process-max-steps $cap"
fi
.venv/bin/python -m tpcds_destinations.run --output "$out" --seeds 0 1 2 3 4 5 6 7 8 9 --families GP --sharing unique --rankers \
  --methods goal_recog insight_generic insight_global current predicate_relax attention_belief random \
  $src --process-arm "$arm" --process-share 0.5 --process-n 30 --process-infeasible feasible \
  --process-rationality "$beta" --workers ${WORKERS:-12} "$@"
