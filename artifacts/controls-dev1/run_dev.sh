#!/bin/bash
# The controls' dev run (seeds 0-9): the sweep of env.sh, then the tables.
# usage: WORKERS=12 artifacts/controls-dev1/run_dev.sh
set -e
cd "$(dirname "$0")/../.."
. artifacts/controls-dev1/env.sh
HERE=artifacts/controls-dev1
OUT=$HERE/sweep
[ -e $OUT ] && { echo "$OUT exists; never overwritten" >&2; exit 1; }
SEEDS="0 1 2 3 4 5 6 7 8 9"
{ echo "tpcds-destinations $(git rev-parse HEAD)"; git status --porcelain src tests;
  echo "query-data-predictor $(git -C $QA rev-parse HEAD)"; } > $HERE/commits.txt
date +%s > $HERE/start_epoch
$PY $HERE/build_dbs.py --seeds $SEEDS > $HERE/build_dbs.log 2>&1
date +%s > $HERE/built_epoch
sweep $OUT ${WORKERS:-12} $SEEDS > $HERE/sweep.log 2>&1
date +%s > $HERE/sweep_epoch
$PY $HERE/analyze.py $OUT --output $HERE/analysis > $HERE/analysis.log 2>&1
date +%s > $HERE/end_epoch
echo "done: $HERE/analysis/tables.md"
