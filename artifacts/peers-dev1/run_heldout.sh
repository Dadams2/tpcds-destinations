#!/bin/bash
# Peers ablation, held-out run (tpcds-peers-prereg.md). Run once, only after the
# pre-registration is frozen and committed. Seeds 240-249, used by no earlier run.
# The profile experiment's grid (jobs.sh; run_cell.sh): 5 profiles x 2 arms x 3 goal shares = 30 cells of
# 600 sessions (60 per database), five methods (env.sh).
#
# usage: PREREG=<path to the frozen tpcds-peers-prereg.md> STREAMS=2 WORKERS=24 \
#          artifacts/peers-dev1/run_heldout.sh
#
# Order: (1) the ten shallow databases are built and mined one at a time, in one process
# (artifacts/dials-profiles-dev1/build_dbs.py); (2) only then the cells start, STREAMS at once with WORKERS
# each; (3) the tables (analyze.py) and the verdicts (verdicts.py), only if all 30 cells wrote their points.
# Failures go to $OUT/failures.log.
# It refuses a pre-registration without a **Frozen line that names the code commit in backticks, refuses when
# src/ or the run scripts differ from that commit (committed or not), and refuses to run if the output
# directory exists. RESUME=1 continues an interrupted run (finished cells are kept; no other runner may be
# active), and still refuses once an analysis exists.
#
# TEST=1 exercises the same steps on dev seeds 0 and 1 only, 12 sessions per database, into TEST_OUT (a new
# directory outside artifacts/); it skips the frozen-commit checks and can never touch a held-out seed.
set -e
cd "$(dirname "$0")/../.."
. artifacts/peers-dev1/env.sh
HERE=artifacts/peers-dev1
BUILD=artifacts/dials-profiles-dev1/build_dbs.py
PROTOCOL="src $HERE/env.sh $HERE/run_cell.sh $HERE/jobs.sh $HERE/analyze.py $HERE/verdicts.py $HERE/run_heldout.sh $BUILD"
if [ "$TEST" = 1 ]; then
  SEEDS="0 1"; NDB=2; export N=12
  [ -n "$TEST_OUT" ] || { echo "TEST=1 needs TEST_OUT, a new directory outside artifacts/" >&2; exit 1; }
  case "$(readlink -m "$TEST_OUT")" in "$PWD"/artifacts/*) echo "TEST_OUT must be outside artifacts/" >&2; exit 1;; esac
  OUT=$TEST_OUT; PREREG=; unset PREREG
  HEAD=$(git rev-parse HEAD)
else
  SEEDS="240 241 242 243 244 245 246 247 248 249"; NDB=10; unset N
  OUT=artifacts/peers-heldout1
  [ -f "$PREREG" ] || { echo "PREREG must name the frozen pre-registration" >&2; exit 1; }
  grep -q '^\*\*Frozen' "$PREREG" || { echo "$PREREG is not frozen (no **Frozen line)" >&2; exit 1; }
  FROZEN=$(grep -m1 '^\*\*Frozen' "$PREREG" | grep -oE '`[0-9a-f]{7,40}`' | head -1 | tr -d '`')
  [ -n "$FROZEN" ] || { echo "the **Frozen line of $PREREG names no code commit (\`<hash>\`)" >&2; exit 1; }
  HEAD=$(git rev-parse HEAD)
  git merge-base --is-ancestor "$FROZEN" HEAD 2>/dev/null \
    || { echo "frozen code commit $FROZEN is not this worktree's HEAD ($HEAD) or an ancestor of it" >&2; exit 1; }
  git diff --quiet "$FROZEN" HEAD -- $PROTOCOL || { echo "src/ or the run scripts changed since $FROZEN" >&2; exit 1; }
  [ -z "$(git status --porcelain $PROTOCOL)" ] || { echo "src/ or the run scripts differ from $HEAD; commit or discard first" >&2; exit 1; }
  PREREG=$(readlink -f "$PREREG")
fi
[ -e $OUT/analysis ] && { echo "$OUT/analysis exists; refusing to overwrite" >&2; exit 1; }
if [ -e $OUT ]; then
  [ "$RESUME" = 1 ] || { echo "$OUT exists; refusing to overwrite (RESUME=1 continues an interrupted run)" >&2; exit 1; }
  find $OUT/cells -maxdepth 1 -name '*.lock' -type d -exec rmdir {} + 2>/dev/null || true
fi
mkdir -p $OUT/cells
[ -z "$PREREG" ] || [ -f $OUT/prereg-copy.md ] || cp "$PREREG" $OUT/prereg-copy.md
[ -f $OUT/start_epoch ] || date +%s > $OUT/start_epoch
{ echo "tpcds-destinations $HEAD"; git status --porcelain src $HERE $BUILD;
  echo "query-data-predictor $(git -C $QA rev-parse HEAD)"; } >> $OUT/commits.txt
fail() { echo "$(date +%T) $*" | tee -a $OUT/failures.log >&2; }

# (1) databases, serially: one process, one seed after another; no cell starts before this returns
$PY $BUILD --seeds $SEEDS ${PREREG:+--prereg "$PREREG"} >> $OUT/build_dbs.log 2>&1 \
  || { fail "database build FAILED (see $OUT/build_dbs.log)"; exit 1; }
[ "$(grep -c ' valid ' $OUT/build_dbs.log)" -ge $NDB ] || { fail "fewer than $NDB databases built"; exit 1; }
date +%s > $OUT/built_epoch

# (2) cells
run_one() {
  profile=$1 arm=$2 share=$3
  out=$OUT/cells/${profile}_${arm}_${share}
  [ -f $out/points.csv.gz ] && return 0
  mkdir $out.lock 2>/dev/null || return 0
  s=$(date +%s)
  if $HERE/run_cell.sh $out $profile $arm $share > $out.log 2>&1; then
    echo "$(date +%T) $profile $arm $share $(( $(date +%s)-s ))s"
  else
    echo "$(date +%T) cell $profile $arm $share FAILED (see $out.log)" | tee -a $OUT/failures.log
  fi
  rmdir $out.lock 2>/dev/null || true
}
export -f run_one; export OUT HERE SEEDS PREREG
bash $HERE/jobs.sh > $OUT/jobs.txt
cat $OUT/jobs.txt | xargs -P ${STREAMS:-2} -L 1 bash -c 'run_one "$@"' _ || true
date +%s > $OUT/cells_epoch

# (3) tables and verdicts, only over the complete grid
missing=0
while read -r profile arm share; do
  [ -f $OUT/cells/${profile}_${arm}_${share}/points.csv.gz ] || { fail "missing cell $profile $arm $share"; missing=1; }
done < $OUT/jobs.txt
[ $missing = 0 ] || { fail "run incomplete; no analysis written (fix the cause, then RESUME=1)"; exit 1; }
$PY $HERE/analyze.py --cells $OUT/cells/*/ --output $OUT/analysis > $OUT/analysis.log 2>&1 \
  || { fail "analyze FAILED (see $OUT/analysis.log)"; exit 1; }
$PY $HERE/verdicts.py $OUT/analysis > $OUT/analysis/verdicts.md || { fail "verdicts FAILED"; exit 1; }
date +%s > $OUT/end_epoch
echo "done: $OUT/analysis/tables.md, $OUT/analysis/verdicts.md"
