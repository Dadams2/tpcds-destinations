#!/bin/bash
# GP v2 held-out run (tpcds-gp-prereg.md): run once, only after the pre-registration is frozen.
# Realisation as in the dev2 grid: infeasible actions skipped, per-profile step caps (process_sim.STEP_CAP).
# usage: PREREG=<path to the frozen tpcds-gp-prereg.md> artifacts/gp-v2-dev/run_heldout.sh
set -e
cd "$(dirname "$0")/../.."
[ -f "$PREREG" ] || { echo "PREREG must name the frozen pre-registration" >&2; exit 1; }
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
SEEDS="180 181 182 183 184 185 186 187 188 189"
OUT=artifacts/gp-v2-heldout1
mkdir -p $OUT/cells $OUT/generated
.venv/bin/python -m tpcds_destinations.shallow --seeds $SEEDS --workers 10 > $OUT/build-shallow.log 2>&1
for share in 0.5 0.25 0.75; do
  for arm in shallow-2 shallow-1; do
    for p in react_ida sqlshare rda esw trivago; do
      out=$OUT/cells/${p}_${arm}_${share}
      [ -f $out/points.csv.gz ] && continue
      cap=$(.venv/bin/python -c "from tpcds_destinations.process_sim import STEP_CAP; print(STEP_CAP['$p'])")
      MAXSTEPS=$cap INFEASIBLE=skip WORKERS=${WORKERS:-48} artifacts/gp-v2-dev/run_cell.sh $out $p $arm $share 60 $SEEDS > $out.log 2>&1
      echo "$(date +%T) $p $arm $share" >> $OUT/run.log
    done
  done
done
for p in react_ida sqlshare rda esw trivago; do
  read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m, STEP_CAP as c; print(m('$p', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), c['$p'])")
  for arm in whole shallow-2 shallow-1; do
    [ -d $OUT/generated/${p}_${arm} ] && continue
    .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $p --arm $arm \
      --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 --max-steps $cap --infeasible skip --seeds $SEEDS \
      --workers 10 --prereg "$PREREG" --output $OUT/generated/${p}_${arm} > $OUT/generated/${p}_${arm}.log 2>&1
  done
done
.venv/bin/python -m tpcds_destinations.gp_eval --cells $OUT/cells/*/ --generated $OUT/generated \
  --real-steps $QA/artifacts/exploration-logs-v2/steps.parquet --output $OUT/analysis > $OUT/analysis.log 2>&1
