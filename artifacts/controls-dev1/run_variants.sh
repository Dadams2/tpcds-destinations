#!/bin/bash
# Dev only (seeds 0-9): every pool_overlap variant on G1 at beta-hat, to choose the primary variant.
# usage: WORKERS=12 artifacts/controls-dev1/run_variants.sh
set -e
cd "$(dirname "$0")/../.."
. artifacts/controls-dev1/env.sh
OUT=artifacts/controls-dev1/variants
[ -e $OUT ] && { echo "$OUT exists; never overwritten" >&2; exit 1; }
VARIANTS=$($PY -c "from tpcds_destinations.controls import VARIANTS; print(' '.join(VARIANTS))")
$PY -m tpcds_destinations.run --output $OUT --sf 1 --seeds 0 1 2 3 4 5 6 7 8 9 --betas 3.87 --families G1 \
  --sharing unique --p-back 0.35 --p-typo 0.04 --rankers --workers ${WORKERS:-12} \
  --methods insight_global attention_belief insight_context insight_generic goal_recog $VARIANTS
