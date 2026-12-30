#!/bin/bash
# GP v2 dev, after the drift fix: generated sessions only (no scoring), per profile and arm at directed share 0.5,
# for arrival rates (whole plants: descriptive) and the realised-session checks.
cd "$(dirname "$0")/../.."
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for p in react_ida sqlshare rda esw trivago; do
  read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m; print(m('$p', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), __import__('tpcds_destinations.process_sim').process_sim.STEP_CAP['$p'])")
  for arm in whole shallow-2 shallow-1; do
    out=artifacts/gp-v2-dev2/generated/${p}_${arm}
    [ -d $out ] && continue
    .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $p --arm $arm \
      --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 --max-steps $cap --infeasible skip \
      --seeds 0 1 2 3 4 5 6 7 8 9 --workers 10 --output $out > $out.log 2>&1 && echo "$p $arm done" || echo "$p $arm FAILED"
  done
done
