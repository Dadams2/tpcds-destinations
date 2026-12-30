#!/bin/bash
# One cell of the dials-on-fitted-profiles dev run (seeds 0-9 only): run_cell.sh OUT PROFILE ARM [dial flags...]
# PROFILE: esw or sqlshare, the frozen GP v2 per-source fits exactly as GP v2 and the beta runs used them
# (search-paper tpcds-gp-prereg.md, tpcds-beta-prereg.md; artifacts/gp-beta-dev1/run_cell.sh): the profile's
# length model (process_sim.LENGTH_MODEL), directed-v1 depths, infeasible actions skipped, the profile's step
# cap (process_sim.STEP_CAP: ESW 157, SQLShare 60). beta 3.87, directed share 0.5, 60 sessions per block.
set -e
out=$1 profile=$2 arm=$3; shift 3
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
cap=$(.venv/bin/python -c "from tpcds_destinations.process_sim import STEP_CAP; print(STEP_CAP['$profile'])")
.venv/bin/python -m tpcds_destinations.run --output "$out" --seeds ${SEEDS:-0 1 2 3 4 5 6 7 8 9} --families GP --sharing unique --rankers \
  --methods goal_recog insight_generic insight_global current predicate_relax attention_belief random \
  --process-fits profiles/process-model-v1 profiles/process-model-v2-length-lognormal \
  --process-profile "$profile" --process-arm "$arm" --process-share 0.5 --process-n 60 \
  --process-depths profiles/directed-v1/directed.json --process-max-steps $cap --process-infeasible skip \
  --process-rationality 3.87 --workers ${WORKERS:-12} ${PREREG:+--prereg "$PREREG"} "$@"
