#!/bin/bash
# GP rationality dev: generated sessions only (no scoring), per profile, arm and beta at share 0.5, 100 per seed,
# for arrival rates and drift against the real log (gp_eval grounding; directed and undirected sessions).
cd "$(dirname "$0")/../.."
OUT=artifacts/gp-beta-dev1/generated
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p $OUT
for p in react_ida sqlshare rda esw trivago; do
  read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m, STEP_CAP as c; print(m('$p', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), c['$p'])")
  for arm in shallow-2 shallow-1; do
    for beta in 0 1 3.87 inf; do
      out=$OUT/${p}_${arm}_b${beta}
      [ -d $out ] && continue
      .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $p --arm $arm \
        --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 --max-steps $cap \
        --infeasible skip --rationality $beta --seeds 0 1 2 3 4 5 6 7 8 9 --workers 10 --output $out > $out.log 2>&1 \
        && echo "$(date +%T) $p $arm b$beta done" || echo "$(date +%T) $p $arm b$beta FAILED"
    done
  done
done
