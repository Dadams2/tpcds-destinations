#!/bin/bash
# GP v2 dev grid after the drift fix: infeasible actions skipped (read as views), backtracks to earlier
# displays, per-profile step caps (process_sim.STEP_CAP). Dev seeds 0-9, 30 sessions per block.
cd "$(dirname "$0")/../.."
for share in 0.5 0.25 0.75; do
  for arm in shallow-2 shallow-1; do
    for p in react_ida sqlshare rda esw trivago; do
      out=artifacts/gp-v2-dev2/cells/${p}_${arm}_${share}
      [ -f $out/points.csv.gz ] && continue
      cap=$(PYTHONPATH=src:../query-data-predictor/src .venv/bin/python -c "from tpcds_destinations.process_sim import STEP_CAP; print(STEP_CAP['$p'])")
      s=$(date +%s)
      MAXSTEPS=$cap INFEASIBLE=skip WORKERS=${WORKERS:-24} artifacts/gp-v2-dev/run_cell.sh $out $p $arm $share 30 0 1 2 3 4 5 6 7 8 9 > $out.log 2>&1 \
        && echo "$(date +%T) $p $arm $share $(( $(date +%s)-s ))s" || echo "$(date +%T) $p $arm $share FAILED"
    done
  done
done
