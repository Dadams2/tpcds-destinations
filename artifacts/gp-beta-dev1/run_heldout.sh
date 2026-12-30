#!/bin/bash
# GP rationality held-out run (tpcds-beta-prereg.md): run once, only after the pre-registration is
# frozen and committed. Seeds 190-199. Realisation as GP v2 dev2/held-out: infeasible actions skipped,
# per-profile step caps. Directed share 0.5, 60 sessions per block.
# usage: PREREG=<path to the frozen tpcds-beta-prereg.md> artifacts/gp-beta-dev1/run_heldout.sh
set -e
cd "$(dirname "$0")/../.."
[ -f "$PREREG" ] || { echo "PREREG must name the frozen pre-registration" >&2; exit 1; }
grep -q '^\*\*Frozen' "$PREREG" || { echo "$PREREG is not frozen (no **Frozen line)" >&2; exit 1; }
QA=../query-data-predictor
export PYTHONPATH=src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export PREREG
SEEDS="190 191 192 193 194 195 196 197 198 199"
OUT=artifacts/gp-beta-heldout1
mkdir -p $OUT/cells $OUT/generated
.venv/bin/python -m tpcds_destinations.shallow --seeds $SEEDS --workers 10 > $OUT/build-shallow.log 2>&1
for beta in inf 0 3.87 1 label; do
  for arm in shallow-2 shallow-1; do
    for p in esw react_ida sqlshare rda trivago; do
      out=$OUT/cells/${p}_${arm}_0.5_b${beta}
      [ -f $out/points.csv.gz ] && continue
      WORKERS=${WORKERS:-48} artifacts/gp-beta-dev1/run_cell.sh $out $p $arm 0.5 60 $beta $SEEDS > $out.log 2>&1
      echo "$(date +%T) $p $arm b$beta" >> $OUT/run.log
    done
  done
done
for p in react_ida sqlshare rda esw trivago; do
  read model cap < <(.venv/bin/python -c "from tpcds_destinations.process_sim import profile_model as m, STEP_CAP as c; print(m('$p', 'profiles/process-model-v1', 'profiles/process-model-v2-length-lognormal'), c['$p'])")
  for arm in shallow-2 shallow-1; do
    for beta in 0 1 3.87 inf; do
      [ -d $OUT/generated/${p}_${arm}_b${beta} ] && continue
      .venv/bin/python -m tpcds_destinations.process_sim generate --model $model --profile $p --arm $arm \
        --directed-share 0.5 --depths profiles/directed-v1/directed.json --per-seed 100 --max-steps $cap \
        --infeasible skip --rationality $beta --seeds $SEEDS --workers 10 --prereg "$PREREG" \
        --output $OUT/generated/${p}_${arm}_b${beta} > $OUT/generated/${p}_${arm}_b${beta}.log 2>&1
    done
  done
done
.venv/bin/python -m tpcds_destinations.gp_eval --cells $OUT/cells/*/ --generated $OUT/generated \
  --real-steps $QA/artifacts/exploration-logs-v2/steps.parquet --output $OUT/analysis > $OUT/analysis.log 2>&1
