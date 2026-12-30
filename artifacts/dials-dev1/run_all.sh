#!/bin/bash
# Dials dev sweep (seeds 0-9 only): one dial at a time, the others off, on the literature base
# (beta 3.87 and inf) and on the frozen GP v2 profiles ESW and SQLShare (beta 3.87, a subset),
# arms shallow-2 and shallow-1. gamma 0 and alpha 0 are the 'off' cell (identical by construction,
# tests/test_dials.py). Stop-rule and fixed-budget parameters are matched on mean session length
# to the literature base (calibration.md). STREAMS cells at once, WORKERS each.
cd "$(dirname "$0")/../.."
OUT=artifacts/dials-dev1
mkdir -p $OUT/cells
[ -f $OUT/matched.env ] && source $OUT/matched.env  # ASP_<arm>_<beta>, FRU_, MVT_, CUT_, B0_ (calibration.md)
jobs_list() {
  for arm in shallow-2 shallow-1; do for beta in 3.87 inf; do
    a=${arm/-/}; b=${beta/./}
    echo "lit $arm $beta off"
    for g in 0.1 0.25 0.65 1; do for goal in unrelated related; do
      echo "lit $arm $beta g${g}${goal:0:1} --process-gamma $g --process-switch-goal $goal"; done; done
    for al in 0.5 1; do echo "lit $arm $beta a$al --process-alpha $al"; done
    v=ASP_${a}_${b}; echo "lit $arm $beta aspiration --process-stop aspiration --process-stop-params ${!v}"
    v=FRU_${a}_${b}; echo "lit $arm $beta frustration --process-stop frustration --process-stop-params ${!v}"
    v=MVT_${a}_${b}; echo "lit $arm $beta mvt --process-stop mvt --process-stop-params ${!v}"
    v=CUT_${a}_${b}; echo "lit $arm $beta cutoff --process-stop cutoff --process-stop-params ${!v}"
    v=B0_${a}_${b}; echo "lit $arm $beta budfixed --process-budget green --process-budget-params b0=${!v},g=0"
    echo "lit $arm $beta budgreen --process-budget green --process-budget-params b0=${!v},g=3"
  done; done
  for p in esw sqlshare; do for arm in shallow-2 shallow-1; do
    echo "$p $arm 3.87 off"
    echo "$p $arm 3.87 g0.25u --process-gamma 0.25"
    echo "$p $arm 3.87 g1u --process-gamma 1"
    echo "$p $arm 3.87 a1 --process-alpha 1"
    echo "$p $arm 3.87 aspiration --process-stop aspiration --process-stop-params a0=0.8,delta=0.018"
    echo "$p $arm 3.87 budgreen --process-budget green --process-budget-params b0=5,g=3"
  done; done
}
run_one() {
  base=$1 arm=$2 beta=$3 name=$4; shift 4
  out=$OUT/cells/${base}_${arm}_b${beta}_${name}
  [ -f $out/points.csv.gz ] && return
  mkdir $out.lock 2>/dev/null || return  # another runner has this cell
  s=$(date +%s)
  $OUT/run_cell.sh $out $base $arm $beta "$@" > $out.log 2>&1 \
    && echo "$(date +%T) $base $arm b$beta $name $(( $(date +%s)-s ))s" || echo "$(date +%T) $base $arm b$beta $name FAILED"
}
export -f run_one; export OUT
date +%s > $OUT/start_epoch
jobs_list | grep -v -E "${SKIP:-^$}" > $OUT/jobs.txt
cat $OUT/jobs.txt | xargs -P ${STREAMS:-4} -L 1 bash -c 'run_one "$@"' _
date +%s > $OUT/end_epoch
