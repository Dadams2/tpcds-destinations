#!/bin/bash
# Dials on the log-fitted profiles, held-out run (tpcds-dials-profiles-prereg.md). Run once, only
# after the pre-registration is frozen and committed. Seeds 220-229, used by no earlier run.
# The frozen GP v2 ESW and SQLShare fits (run_cell.sh), beta 3.87, directed share 0.5, 60 sessions per block
# (600 per cell), arms shallow-2 and shallow-1, 9 settings each (jobs.sh): 36 cells.
#
# usage: PREREG=<path to the frozen tpcds-dials-profiles-prereg.md> STREAMS=4 WORKERS=12 \
#          artifacts/dials-profiles-dev1/run_heldout.sh
#
# Order: (1) the ten shallow databases are built and mined one at a time, in one process (build_dbs.py);
# (2) only then the cells start, STREAMS at once with WORKERS each; (3) generated-only sessions;
# (4) gp_eval and the summary tables, only if all 36 cells finished. Failures go to $OUT/failures.log.
# It refuses a pre-registration without a **Frozen line, and refuses to run if the output directory exists.
# RESUME=1 continues an interrupted run (finished cells are kept; no other runner may be active), and still
# refuses once an analysis exists.
set -e
cd "$(dirname "$0")/../.."
HERE=artifacts/dials-profiles-dev1
OUT=artifacts/dials-profiles-heldout1
SEEDS="220 221 222 223 224 225 226 227 228 229"
[ -f "$PREREG" ] || { echo "PREREG must name the frozen pre-registration" >&2; exit 1; }
grep -q '^\*\*Frozen' "$PREREG" || { echo "$PREREG is not frozen (no **Frozen line)" >&2; exit 1; }
PREREG=$(readlink -f "$PREREG")
[ -e $OUT/analysis ] && { echo "$OUT/analysis exists; refusing to overwrite" >&2; exit 1; }
if [ -e $OUT ]; then
  [ "$RESUME" = 1 ] || { echo "$OUT exists; refusing to overwrite (RESUME=1 continues an interrupted run)" >&2; exit 1; }
  find $OUT/cells -maxdepth 1 -name '*.lock' -type d -exec rmdir {} + 2>/dev/null || true
fi
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
mkdir -p $OUT/cells $OUT/generated
[ -f $OUT/prereg-copy.md ] || cp "$PREREG" $OUT/prereg-copy.md
[ -f $OUT/start_epoch ] || date +%s > $OUT/start_epoch
{ echo "tpcds-destinations $(git rev-parse HEAD)"; git status --short src presets $HERE;
  echo "query-data-predictor $(git -C $QA rev-parse HEAD)"; } >> $OUT/commits.txt
fail() { echo "$(date +%T) $*" | tee -a $OUT/failures.log >&2; }

# (1) databases, serially: one process, one seed after another; no cell starts before this returns
.venv/bin/python $HERE/build_dbs.py --seeds $SEEDS --prereg "$PREREG" >> $OUT/build_dbs.log 2>&1 \
  || { fail "database build FAILED (see $OUT/build_dbs.log)"; exit 1; }
[ "$(grep -c ' valid ' $OUT/build_dbs.log)" -ge 10 ] || { fail "fewer than ten databases built"; exit 1; }
date +%s > $OUT/built_epoch

# (2) cells
run_one() {
  profile=$1 arm=$2 name=$3; shift 3
  out=$OUT/cells/${profile}_${arm}_b3.87_${name}
  [ -f $out/points.csv.gz ] && return 0
  mkdir $out.lock 2>/dev/null || return 0
  s=$(date +%s)
  if $HERE/run_cell.sh $out $profile $arm "$@" > $out.log 2>&1; then
    echo "$(date +%T) $profile $arm $name $(( $(date +%s)-s ))s"
  else
    echo "$(date +%T) cell $profile $arm $name FAILED (see $out.log)" | tee -a $OUT/failures.log
  fi
  rmdir $out.lock 2>/dev/null || true
}
# (3) generated-only sessions, 100 per seed
gen_one() {
  profile=$1 arm=$2 name=$3; shift 3
  out=$OUT/generated/${profile}_${arm}_b3.87_${name}
  [ -d $out ] && return 0
  flags=$(echo "$@" | sed 's/--process-/--/g')
  read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m, STEP_CAP as c; print(m('$profile', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), c['$profile'])")
  .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $profile --arm $arm \
    --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 --max-steps $cap \
    --infeasible skip --rationality 3.87 --seeds $SEEDS --workers 10 --prereg "$PREREG" --output $out $flags \
    > $out.log 2>&1 || echo "$(date +%T) generate $profile $arm $name FAILED (see $out.log)" | tee -a $OUT/failures.log
}
export -f run_one gen_one; export OUT HERE SEEDS PREREG QA
bash $HERE/jobs.sh > $OUT/jobs.txt
cat $OUT/jobs.txt | xargs -P ${STREAMS:-4} -L 1 bash -c 'run_one "$@"' _ || true
date +%s > $OUT/cells_epoch
cat $OUT/jobs.txt | xargs -P 4 -L 1 bash -c 'gen_one "$@"' _ || true

# (4) analysis, only over the complete grid
missing=0
while read -r profile arm name _; do
  [ -f $OUT/cells/${profile}_${arm}_b3.87_${name}/points.csv.gz ] || { fail "missing cell $profile $arm $name"; missing=1; }
  [ -f $OUT/generated/${profile}_${arm}_b3.87_${name}/labels.csv ] || { fail "missing generated $profile $arm $name"; missing=1; }
done < $OUT/jobs.txt
[ $missing = 0 ] || { fail "run incomplete; no analysis written (fix the cause, then RESUME=1)"; exit 1; }
.venv/bin/python -m tpcds_destinations.gp_eval --cells $OUT/cells/*/ --generated $OUT/generated \
  --real-steps $QA/artifacts/exploration-logs-v2/steps.parquet --output $OUT/analysis > $OUT/analysis.log 2>&1 \
  || { fail "gp_eval FAILED (see $OUT/analysis.log)"; exit 1; }
.venv/bin/python $HERE/summarize.py $OUT/analysis > /dev/null || { fail "summarize FAILED"; exit 1; }
date +%s > $OUT/end_epoch
echo "done: $OUT/analysis/tables.md"
