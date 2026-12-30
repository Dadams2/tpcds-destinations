#!/bin/bash
# GP v2 drift check (dev seeds 0-9): generated sessions per profile under each way of handling an
# infeasible action, with the per-profile step cap (process_sim.STEP_CAP). Whole arm, share 0.5.
cd "$(dirname "$0")/../.."
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for mode in redraw skip end; do
  for p in react_ida sqlshare rda esw trivago; do
    read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m, STEP_CAP as c; print(m('$p', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), c['$p'])")
    out=artifacts/gp-v2-drift/generated-$mode/${p}_whole
    [ -d $out ] && continue
    mkdir -p $(dirname $out)
    .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $p --arm whole \
      --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 --max-steps $cap \
      --infeasible $mode --seeds 0 1 2 3 4 5 6 7 8 9 --workers 10 --output $out > $out.log 2>&1 \
      && echo "$mode $p done" || echo "$mode $p FAILED"
  done
done
