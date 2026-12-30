#!/bin/bash
# GP v2 dev: generated sessions only (no scoring), per profile and arm at directed share 0.5,
# for arrival rates (whole plants: descriptive) and the realised-session checks.
cd "$(dirname "$0")/../.."
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for p in react_ida sqlshare rda esw trivago; do
  model=$(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m; print(m('$p', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'))")
  for arm in whole shallow-2 shallow-1; do
    out=artifacts/gp-v2-dev/generated/${p}_${arm}
    [ -d $out ] && continue
    .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $p --arm $arm \
      --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 \
      --seeds 0 1 2 3 4 5 6 7 8 9 --workers 10 --output $out > $out.log 2>&1 && echo "$p $arm done" || echo "$p $arm FAILED"
  done
done
