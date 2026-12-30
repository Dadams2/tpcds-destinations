#!/bin/bash
# Dials held-out run (tpcds-dials-prereg.md): run once, only after the pre-registration is frozen and
# committed. Seeds 200-209. Literature base (presets/literature-base: infeasible actions redrawn among feasible
# kinds), beta 3.87, directed share 0.5, 60 sessions per block, arms shallow-2 and shallow-1, 20 dial settings each.
# usage: PREREG=<path to the frozen tpcds-dials-prereg.md> artifacts/dials-dev2/run_heldout.sh
set -e
cd "$(dirname "$0")/../.."
[ -f "$PREREG" ] || { echo "PREREG must name the frozen pre-registration" >&2; exit 1; }
grep -q '^\*\*Frozen' "$PREREG" || { echo "$PREREG is not frozen (no **Frozen line)" >&2; exit 1; }
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
OUT=artifacts/dials-heldout1
SEEDS="200 201 202 203 204 205 206 207 208 209"
[ -e $OUT/analysis ] && { echo "$OUT/analysis exists; refusing to overwrite" >&2; exit 1; }
mkdir -p $OUT/cells $OUT/generated
cp "$PREREG" $OUT/prereg-copy.md
jobs_list() {
  for arm in shallow-2 shallow-1; do
    if [ $arm = shallow-2 ]; then asp=0.9; fru=9; mvt=10; cut=0.06; else asp=1.0; fru=11; mvt=11; cut=0.02; fi
    echo "$arm off"
    for g in 0.1 0.25 0.65 1; do echo "$arm g${g}u --process-gamma $g --process-switch-goal unrelated"; done
    for g in 0.25 1; do echo "$arm g${g}r --process-gamma $g --process-switch-goal related"; done
    for al in 0.5 1; do echo "$arm a$al --process-alpha $al"; done
    echo "$arm litaspiration --process-stop aspiration --process-stop-params a0=0.8,delta=0.018"
    echo "$arm litfrustration --process-stop frustration --process-stop-params k=5"
    echo "$arm litmvt --process-stop mvt --process-stop-params w=3"
    echo "$arm litcutoff --process-stop cutoff --process-stop-params c=0.325"
    echo "$arm aspiration --process-stop aspiration --process-stop-params a0=$asp,delta=0.018"
    echo "$arm frustration --process-stop frustration --process-stop-params k=$fru"
    echo "$arm mvt --process-stop mvt --process-stop-params w=$mvt"
    echo "$arm cutoff --process-stop cutoff --process-stop-params c=$cut"
    echo "$arm budfixed --process-budget green --process-budget-params b0=15,g=0"
    echo "$arm budgreen --process-budget green --process-budget-params b0=15,g=3"
    echo "$arm budlit --process-budget green --process-budget-params b0=5,g=3"
  done
}
run_one() {
  arm=$1 name=$2; shift 2
  out=$OUT/cells/lit_${arm}_b3.87_${name}
  [ -f $out/points.csv.gz ] && return
  mkdir $out.lock 2>/dev/null || return
  s=$(date +%s)
  .venv/bin/python -m tpcds_destinations.run --output "$out" --seeds $SEEDS --families GP --sharing unique --rankers \
    --methods goal_recog insight_generic insight_global current predicate_relax attention_belief random \
    --process-preset literature-base --process-arm "$arm" --process-share 0.5 --process-n 60 \
    --process-infeasible feasible --process-rationality 3.87 --workers ${WORKERS:-12} --prereg "$PREREG" "$@" \
    > $out.log 2>&1 && echo "$(date +%T) $arm $name $(( $(date +%s)-s ))s" || echo "$(date +%T) $arm $name FAILED"
}
gen_one() {
  arm=$1 name=$2; shift 2
  out=$OUT/generated/lit_${arm}_b3.87_${name}
  [ -d $out ] && return
  .venv/bin/python -m tpcds_destinations.process_sim generate --preset literature-base --max-steps 60 --arm $arm \
    --directed-share 0.5 --per-seed 100 --infeasible feasible --rationality 3.87 --seeds $SEEDS --workers 10 \
    --prereg "$PREREG" --output $out $(echo "$@" | sed 's/--process-/--/g') > $out.log 2>&1 || echo "$arm $name generate FAILED"
}
export -f run_one gen_one; export OUT SEEDS PREREG
date +%s > $OUT/start_epoch
jobs_list > $OUT/jobs.txt
cat $OUT/jobs.txt | xargs -P ${STREAMS:-4} -L 1 bash -c 'run_one "$@"' _
cat $OUT/jobs.txt | xargs -P 4 -L 1 bash -c 'gen_one "$@"' _
.venv/bin/python -m tpcds_destinations.gp_eval --cells $OUT/cells/*/ --generated $OUT/generated \
  --real-steps $QA/artifacts/exploration-logs-v2/steps.parquet --output $OUT/analysis
.venv/bin/python artifacts/dials-dev2/summarize.py $OUT/analysis > /dev/null
date +%s > $OUT/end_epoch
