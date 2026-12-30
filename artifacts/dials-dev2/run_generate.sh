#!/bin/bash
# Generated sessions (no scoring) for every cell of jobs.txt, 100 per seed, seeds 0-9: length, action mix,
# arrival, satisfaction and adoption per setting, and drift against the real log (GP v2 profiles) or the
# literature model's intended mix and lengths (gp_eval grounding).
cd "$(dirname "$0")/../.."
OUT=artifacts/dials-dev2
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p $OUT/generated
gen_one() {
  base=$1 arm=$2 beta=$3 name=$4; shift 4
  out=$OUT/generated/${base}_${arm}_b${beta}_${name}
  [ -d $out ] && return
  flags=$(echo "$@" | sed 's/--process-/--/g')
  if [ "$base" = lit ]; then src="--preset literature-base --max-steps 60"
  else
    read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m, STEP_CAP as c; print(m('$base', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), c['$base'])")
    src="--model $model --profile $base --depths profiles/directed-v1/directed.json --max-steps $cap"
  fi
  .venv/bin/python -m tpcds_destinations.process_sim generate $src --arm $arm --directed-share 0.5 --per-seed 100 \
    --infeasible feasible --rationality $beta --seeds 0 1 2 3 4 5 6 7 8 9 --workers ${GWORKERS:-10} --output $out $flags > $out.log 2>&1 \
    || echo "$base $arm $beta $name FAILED"
}
export -f gen_one; export OUT QA
cat $OUT/jobs.txt | xargs -P ${STREAMS:-3} -L 1 bash -c 'gen_one "$@"' _
