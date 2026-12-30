#!/bin/bash
# Controls for goal recognition, held-out run (tpcds-controls-prereg.md). Run once, only
# after the pre-registration is frozen and committed. Seeds 230-239, used by no earlier run.
# One sweep (env.sh): G1 at beta-hat 3.87 and the row-overlap analyst GR, whole destinations, unique
# sharing, 28 sessions per block (24 with a destination), seven methods.
#
# usage: PREREG=<path to the frozen tpcds-controls-prereg.md> WORKERS=48 \
#          artifacts/controls-dev1/run_heldout.sh
#
# Order: (1) the ten databases are built and mined one at a time, in one process (build_dbs.py);
# (2) only then the sweep starts, with WORKERS processes; (3) the tables (analyze.py) and the verdicts
# (verdicts.py), only if the sweep wrote its points. Failures go to $OUT/failures.log.
# It refuses a pre-registration without a **Frozen line that names the code commit in backticks,
# refuses when src/ or the run scripts differ from that commit (committed or not), and refuses to run
# if the output directory exists. RESUME=1 continues an interrupted sweep (finished sessions are kept; no other
# runner may be active), and still refuses once the points or an analysis exist.
set -e
cd "$(dirname "$0")/../.."
. artifacts/controls-dev1/env.sh
HERE=artifacts/controls-dev1
OUT=artifacts/controls-heldout1
SEEDS="230 231 232 233 234 235 236 237 238 239"
[ -f "$PREREG" ] || { echo "PREREG must name the frozen pre-registration" >&2; exit 1; }
grep -q '^\*\*Frozen' "$PREREG" || { echo "$PREREG is not frozen (no **Frozen line)" >&2; exit 1; }
FROZEN=$(grep -m1 '^\*\*Frozen' "$PREREG" | grep -oE '`[0-9a-f]{7,40}`' | head -1 | tr -d '`')
[ -n "$FROZEN" ] || { echo "the **Frozen line of $PREREG names no code commit (\`<hash>\`)" >&2; exit 1; }
HEAD=$(git rev-parse HEAD)
PROTOCOL="src $HERE/env.sh $HERE/build_dbs.py $HERE/analyze.py $HERE/verdicts.py $HERE/run_heldout.sh"
git merge-base --is-ancestor "$FROZEN" HEAD 2>/dev/null \
  || { echo "frozen code commit $FROZEN is not this worktree's HEAD ($HEAD) or an ancestor of it" >&2; exit 1; }
git diff --quiet "$FROZEN" HEAD -- $PROTOCOL || { echo "src/ or the run scripts changed since $FROZEN" >&2; exit 1; }
[ -z "$(git status --porcelain $PROTOCOL)" ] || { echo "src/ or the run scripts differ from $HEAD; commit or discard first" >&2; exit 1; }
PREREG=$(readlink -f "$PREREG")
[ -e $OUT/analysis ] && { echo "$OUT/analysis exists; refusing to overwrite" >&2; exit 1; }
[ -e $OUT/sweep/points.csv.gz ] && { echo "$OUT/sweep has its points; refusing to rerun" >&2; exit 1; }
if [ -e $OUT ]; then
  [ "$RESUME" = 1 ] || { echo "$OUT exists; refusing to overwrite (RESUME=1 continues an interrupted run)" >&2; exit 1; }
fi
mkdir -p $OUT
[ -f $OUT/prereg-copy.md ] || cp "$PREREG" $OUT/prereg-copy.md
[ -f $OUT/start_epoch ] || date +%s > $OUT/start_epoch
{ echo "tpcds-destinations $HEAD"; git status --porcelain src $HERE;
  echo "query-data-predictor $(git -C $QA rev-parse HEAD)"; } >> $OUT/commits.txt
fail() { echo "$(date +%T) $*" | tee -a $OUT/failures.log >&2; }

# (1) databases, serially: one process, one seed after another; the sweep does not start before this returns
$PY $HERE/build_dbs.py --seeds $SEEDS --prereg "$PREREG" >> $OUT/build_dbs.log 2>&1 \
  || { fail "database build FAILED (see $OUT/build_dbs.log)"; exit 1; }
[ "$(grep -c ' valid ' $OUT/build_dbs.log)" -ge 10 ] || { fail "fewer than ten databases built"; exit 1; }
date +%s > $OUT/built_epoch

# (2) the sweep (resumable: run.py keeps finished sessions and writes points.csv.gz only at the end)
sweep $OUT/sweep ${WORKERS:-48} $SEEDS >> $OUT/sweep.log 2>&1 || { fail "sweep FAILED (see $OUT/sweep.log)"; exit 1; }
[ -f $OUT/sweep/points.csv.gz ] || { fail "the sweep wrote no points"; exit 1; }
date +%s > $OUT/sweep_epoch

# (3) tables and verdicts
$PY $HERE/analyze.py $OUT/sweep --output $OUT/analysis > $OUT/analysis.log 2>&1 \
  || { fail "analyze FAILED (see $OUT/analysis.log)"; exit 1; }
$PY $HERE/verdicts.py $OUT/analysis > $OUT/analysis/verdicts.md || { fail "verdicts FAILED"; exit 1; }
date +%s > $OUT/end_epoch
echo "done: $OUT/analysis/tables.md, $OUT/analysis/verdicts.md"
