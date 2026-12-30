# Source from the dials worktree root:  . artifacts/posthoc-review1/env.sh
# Then e.g.:  nice .venv/bin/python artifacts/posthoc-review1/reproduce.py
export POSTHOC_CACHE=${POSTHOC_CACHE:-/tmp/posthoc-review1-cache}
export PYTHONPATH=src:../query-data-predictor/src:artifacts/posthoc-review1
export PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
