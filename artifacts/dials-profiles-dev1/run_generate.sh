#!/bin/bash
# Generated sessions (no scoring) for every cell of jobs.txt, 100 per seed, seeds 0-9: length, action mix,
# arrival and satisfaction per setting, and drift against the real log (gp_eval grounding).
cd "$(dirname "$0")/../.."
OUT=artifacts/dials-profiles-dev1
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
mkdir -p $OUT/generated
gen_one() {
  profile=$1 arm=$2 name=$3; shift 3
  out=$OUT/generated/${profile}_${arm}_b3.87_${name}
  [ -d $out ] && return
  flags=$(echo "$@" | sed 's/--process-/--/g')
  read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m, STEP_CAP as c; print(m('$profile', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), c['$profile'])")
  .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $profile --arm $arm \
    --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 --max-steps $cap \
    --infeasible skip --rationality 3.87 --seeds 0 1 2 3 4 5 6 7 8 9 --workers ${GWORKERS:-10} --output $out $flags \
    > $out.log 2>&1 || echo "$profile $arm $name generate FAILED"
}
export -f gen_one; export OUT QA
cat $OUT/jobs.txt | xargs -P ${STREAMS:-4} -L 1 bash -c 'gen_one "$@"' _
