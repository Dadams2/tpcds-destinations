#!/bin/bash
# Dials on the log-fitted profiles, dev run (seeds 0-9 only): goal switching and the literature-value stop
# rules on the frozen GP v2 ESW and SQLShare fits, beta 3.87, directed share 0.5, arms shallow-2 and
# shallow-1, 60 sessions per block (jobs.sh; 36 cells of 600 sessions). The databases are built and mined
# one at a time first (build_dbs.py); then STREAMS cells run at once with WORKERS each.
cd "$(dirname "$0")/../.."
OUT=artifacts/dials-profiles-dev1
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
mkdir -p $OUT/cells
date +%s > $OUT/start_epoch
.venv/bin/python $OUT/build_dbs.py --seeds 0 1 2 3 4 5 6 7 8 9 > $OUT/build_dbs.log 2>&1 \
  || { echo "database build FAILED (see $OUT/build_dbs.log)"; exit 1; }
run_one() {
  profile=$1 arm=$2 name=$3; shift 3
  out=$OUT/cells/${profile}_${arm}_b3.87_${name}
  [ -f $out/points.csv.gz ] && return
  mkdir $out.lock 2>/dev/null || return  # another runner has this cell
  s=$(date +%s)
  $OUT/run_cell.sh $out $profile $arm "$@" > $out.log 2>&1 \
    && echo "$(date +%T) $profile $arm $name $(( $(date +%s)-s ))s" || echo "$(date +%T) $profile $arm $name FAILED"
  rmdir $out.lock
}
export -f run_one; export OUT
bash $OUT/jobs.sh > $OUT/jobs.txt
cat $OUT/jobs.txt | xargs -P ${STREAMS:-4} -L 1 bash -c 'run_one "$@"' _
date +%s > $OUT/end_epoch
