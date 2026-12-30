#!/bin/bash
# GP rationality dev grid (seeds 0-9 only): 5 profiles x beta {0, 1, 3.87, inf} x arms {shallow-2, shallow-1}
# at directed share 0.5, 30 sessions per block (as gp-v2-dev2), plus two label-following (beta None) cells
# that must reproduce gp-v2-dev2. STREAMS cells run at once, WORKERS each.
cd "$(dirname "$0")/../.."
OUT=artifacts/gp-beta-dev1
SEEDS="0 1 2 3 4 5 6 7 8 9"
mkdir -p $OUT/cells
jobs_list() {
  echo "react_ida shallow-2 label"; echo "sqlshare shallow-1 label"
  for beta in inf 0 3.87 1; do for arm in shallow-2 shallow-1; do for p in esw react_ida sqlshare rda trivago; do
    echo "$p $arm $beta"; done; done; done
}
run_one() {
  p=$1 arm=$2 beta=$3
  out=$OUT/cells/${p}_${arm}_0.5_b${beta}
  [ -f $out/points.csv.gz ] && return
  s=$(date +%s)
  $OUT/run_cell.sh $out $p $arm 0.5 30 $beta $SEEDS > $out.log 2>&1 \
    && echo "$(date +%T) $p $arm b$beta $(( $(date +%s)-s ))s" || echo "$(date +%T) $p $arm b$beta FAILED"
}
export -f run_one; export OUT SEEDS WORKERS
jobs_list | xargs -P ${STREAMS:-2} -L 1 bash -c 'run_one $0 $1 $2'
