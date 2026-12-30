# Environment shared by the peers scripts. Source it from the repository root (this worktree).
QA=../query-data-predictor
PY=${PY:-.venv/bin/python}
export PYTHONPATH=$PWD/src:$QA/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl
# The methods of the ablation: goal recognition with and without other sessions' endpoints among its
# candidates, the endpoints on their own (crowd), and the two comparators of the profile experiment's
# registered leads (mining with roles at two to go, the local heuristic at one to go).
METHODS="goal_recog goal_recog_nopeers crowd insight_global attention_belief"
