#!/bin/bash
# Peers ablation, dev run (seeds 0-9 only): the profile experiment's grid (jobs.sh; 30 cells of 600 sessions)
# with goal recognition run with and without other sessions' endpoints (env.sh). The dev shallow databases
# exist already and are built and mined (build_dbs.py checks, one at a time); then STREAMS cells run at
# once with WORKERS each.
cd "$(dirname "$0")/../.."
OUT=artifacts/peers-dev1
. $OUT/env.sh
mkdir -p $OUT/cells
[ -f $OUT/start_epoch ] || date +%s > $OUT/start_epoch
$PY artifacts/dials-profiles-dev1/build_dbs.py --seeds 0 1 2 3 4 5 6 7 8 9 > $OUT/build_dbs.log 2>&1 \
  || { echo "database build FAILED (see $OUT/build_dbs.log)"; exit 1; }
run_one() {
  profile=$1 arm=$2 share=$3
  out=$OUT/cells/${profile}_${arm}_${share}
  [ -f $out/points.csv.gz ] && return
  mkdir $out.lock 2>/dev/null || return  # another runner has this cell
  s=$(date +%s)
  $OUT/run_cell.sh $out $profile $arm $share > $out.log 2>&1 \
    && echo "$(date +%T) $profile $arm $share $(( $(date +%s)-s ))s" || echo "$(date +%T) $profile $arm $share FAILED"
  rmdir $out.lock
}
export -f run_one; export OUT
bash $OUT/jobs.sh > $OUT/jobs.txt
cat $OUT/jobs.txt | xargs -P ${STREAMS:-2} -L 1 bash -c 'run_one "$@"' _
date +%s > $OUT/end_epoch
