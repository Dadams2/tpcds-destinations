#!/bin/bash
# Dials dev sweep 2 (seeds 0-9 only): the literature base with infeasible actions redrawn among feasible
# kinds (DIALS.md), beta 3.87 and inf, arms shallow-2 and shallow-1; one dial at a time, the others off.
# Stop rules twice: literature parameter values (primary) and values matched on mean session length to the
# base (control; calibration.md). The GP v2 profile cells of dials-dev1 are unaffected (infeasible skip)
# and are not rerun. STREAMS cells at once, WORKERS each.
cd "$(dirname "$0")/../.."
OUT=artifacts/dials-dev2
mkdir -p $OUT/cells
[ -f $OUT/matched.env ] && source $OUT/matched.env  # ASP_<arm>_<beta>, FRU_, MVT_, CUT_, B0_ (calibration.md)
jobs_list() {
  for arm in shallow-2 shallow-1; do for beta in 3.87 inf; do
    a=${arm/-/}; b=${beta/./}
    echo "lit $arm $beta off"
    for g in 0.1 0.25 0.65 1; do for goal in unrelated related; do
      echo "lit $arm $beta g${g}${goal:0:1} --process-gamma $g --process-switch-goal $goal"; done; done
    for al in 0.5 1; do echo "lit $arm $beta a$al --process-alpha $al"; done
    echo "lit $arm $beta litaspiration --process-stop aspiration --process-stop-params a0=0.8,delta=0.018"
    echo "lit $arm $beta litfrustration --process-stop frustration --process-stop-params k=5"
    echo "lit $arm $beta litmvt --process-stop mvt --process-stop-params w=3"
    echo "lit $arm $beta litcutoff --process-stop cutoff --process-stop-params c=0.325"
    v=ASP_${a}_${b}; echo "lit $arm $beta aspiration --process-stop aspiration --process-stop-params ${!v}"
    v=FRU_${a}_${b}; echo "lit $arm $beta frustration --process-stop frustration --process-stop-params ${!v}"
    v=MVT_${a}_${b}; echo "lit $arm $beta mvt --process-stop mvt --process-stop-params ${!v}"
    v=CUT_${a}_${b}; echo "lit $arm $beta cutoff --process-stop cutoff --process-stop-params ${!v}"
    v=B0_${a}_${b}; echo "lit $arm $beta budfixed --process-budget green --process-budget-params b0=${!v},g=0"
    echo "lit $arm $beta budgreen --process-budget green --process-budget-params b0=${!v},g=3"
    echo "lit $arm $beta budlit --process-budget green --process-budget-params b0=5,g=3"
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
