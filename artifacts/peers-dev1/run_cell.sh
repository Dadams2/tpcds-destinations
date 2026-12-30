#!/bin/bash
# One cell of the peers ablation: run_cell.sh OUT PROFILE ARM SHARE
# The profile experiment's configuration exactly (GP v2 held-out, search-paper tpcds-gp-prereg.md;
# artifacts/gp-v2-dev/run_cell.sh with MAXSTEPS and INFEASIBLE as its launcher set them): the frozen per-source
# fits, moves that follow the progress label (no --process-rationality), directed-v1 depths, infeasible
# actions skipped, the profile's step cap, unique sharing, 60 sessions per block. Only the roster differs
# (env.sh). SEEDS defaults to the dev seeds; seeds 100+ need PREREG (run.py refuses otherwise).
set -e
out=$1 profile=$2 arm=$3 share=$4
. artifacts/peers-dev1/env.sh
cap=$($PY -c "from tpcds_destinations.process_sim import STEP_CAP; print(STEP_CAP['$profile'])")
$PY -m tpcds_destinations.run --output "$out" --seeds ${SEEDS:-0 1 2 3 4 5 6 7 8 9} --families GP --sharing unique --rankers \
  --methods $METHODS \
  --process-fits profiles/process-model-v1 profiles/process-model-v2-length-lognormal \
  --process-profile "$profile" --process-arm "$arm" --process-share "$share" --process-n ${N:-60} \
  --process-depths profiles/directed-v1/directed.json --process-max-steps $cap --process-infeasible skip \
  --workers ${WORKERS:-24} ${PREREG:+--prereg "$PREREG"}
