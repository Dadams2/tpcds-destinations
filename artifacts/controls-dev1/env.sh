# Environment shared by the controls scripts. Source it from the repository root (this worktree).
# The interpreter is the main checkout's virtualenv; the source is this worktree's.
QA=../query-data-predictor
PY=${PY:-$( [ -x .venv/bin/python ] && echo .venv/bin/python || echo .venv/bin/python )}
export PYTHONPATH=$PWD/src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
# The sweep both runs share: G1 at beta-hat and GR, whole destinations, unique sharing, the
# goal-directed experiment's noise (back 0.35, typo 0.04, cap 40, 4 null sessions per block).
ROW_BETA=400
ROW_GAIN=jaccard
METHODS="insight_global attention_belief insight_generic goal_recog goal_recog_matched pool_overlap pool_overlap@count:0"
sweep() {  # sweep <output dir> <workers> <seeds...> [-- extra run.py arguments]
  out=$1 workers=$2; shift 2
  $PY -m tpcds_destinations.run --output $out --sf 1 --seeds "$@" --betas 3.87 --families G1 GR \
    --row-beta $ROW_BETA --row-gain $ROW_GAIN --sharing unique --p-back 0.35 --p-typo 0.04 --rankers \
    --workers $workers --methods $METHODS
}
