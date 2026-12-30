"""Elicitation with anchoring: the system shows suggestions while the simulated analyst explores.

After each step, a method proposes up to 5 descriptions. If its top score clears
the threshold (set from a dev run so that it answers on a given share of
prefixes), they are shown. The analyst:
- accepts if any shown description has Jaccard >= 0.5 with their current target,
  and the session ends;
- otherwise, with probability `anchoring`, adopts the top shown description as
  their new target (they are steered), and carries on.

The anchoring draw uses its own random stream, so with anchoring = 0 the
session equals the post-hoc elicitation in run.py. Reports, per method, coverage
and anchoring:
- the share of sessions ending early;
- steps saved against the same session without suggestions;
- wrong showings per session;
- steering harm: the share of sessions whose final destination (accepted or
  arrived) is not the original target.

    python -m tpcds_destinations.elicit --dev-run artifacts/<run> --output artifacts/<out> --seeds 0 1 \
        --methods attention_belief goal_recog --coverage 0.25 0.5 --anchoring 0 0.2
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import math
import multiprocessing
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from .backend import open_db
from .methods import Context
from .registry import METHODS, ORACLE
from .policies import POLICIES, Env
from .run import HIT, TOP_K, _code, _prepare, simulate_block
from .trajectories import GenConfig, Simulator


class _Target:
    def __init__(self, atoms):
        self.atoms = list(atoms)
        self.plant_id = 'steered'
        self.kind = 'steered'


def thresholds(dev_points: pd.DataFrame, methods, coverages) -> dict[tuple[str, float], float]:
    p = _prepare(dev_points)
    p = p[(p.group == 'search') & (p.sharing == 'unique') & (p.kind != 'null') & (p.observed >= 1)]
    out = {}
    for m in methods:
        s = p[p.method == m].score1.dropna()
        for c in coverages:
            out[(m, c)] = float(s.quantile(1 - c)) if (len(s) and c < 1) else -math.inf
    return out


def run_one(spec, opts) -> list[dict]:
    seed, family, beta, sharing, idx, method, coverage, anchoring, thr = spec
    db_dir = opts['db_dirs'][str(seed)]
    backend, scorer = open_db(db_dir)
    sessions = simulate_block(db_dir, seed, family, beta, sharing, opts['n_null'], json.dumps(opts['gen']))
    base = sessions[idx]
    if base.plant is None:
        return []
    crowd = [o.endpoint for j, o in enumerate(sessions) if j != idx]
    original = tuple(base.plant.atoms)
    sim = Simulator(backend.atoms, scorer.jaccard, seed, env=Env(backend) if family in POLICIES else None)
    gen = GenConfig(**{**opts['gen'], 'family': family, 'beta': beta})
    rng_anchor = np.random.default_rng([seed, _code(family), _code(beta), idx, 4242])
    stats = {'shown': 0, 'wrong': 0, 'steered': 0}
    resources = {'models_dir': opts.get('models_dir'), 'family': family}

    def hook(steps, plant):
        L = len(steps) - 1
        # Same random stream as run.run_session, so random methods propose the same candidates.
        ctx = Context(backend, list(steps), crowd,
                      np.random.default_rng([seed, _code(family), _code(beta), _code(sharing), idx, L]),
                      oracle_gen={'family': family, 'beta': beta, 'tau': gen.tau} if method in ORACLE else None,
                      resources=resources)
        cands = METHODS[method](ctx, TOP_K)[:TOP_K]
        if not cands or cands[0][1] < thr:
            return None
        stats['shown'] += 1
        js = scorer.jaccard([d for d, _ in cands], tuple(plant.atoms))
        if max(js) >= HIT:
            return 'stop'
        stats['wrong'] += 1
        if anchoring > 0 and rng_anchor.random() < anchoring:
            stats['steered'] += 1
            return ('retarget', _Target(cands[0][0]))
        return None

    sess = sim.run(base.session_id, base.plant, gen, [seed, _code(family), _code(beta), _code(sharing), idx], on_step=hook)
    final = tuple(sess.plant.atoms)
    ended = sess.stopped is not None
    end_step = sess.stopped if ended else (sess.arrival if sess.arrival is not None else len(sess.steps) - 1)
    harm = scorer.jaccard([final], original)[0] < HIT
    base_end = base.arrival if base.arrival is not None else len(base.steps) - 1
    return [dict(seed=seed, family=family, beta=beta, sharing=sharing, session=idx, kind=base.plant.kind,
                 method=method, coverage=coverage, anchoring=anchoring, threshold=thr, ended_early=ended,
                 base_arrived=base.arrival is not None, steps_saved=base_end - end_step if ended else 0,
                 shown=stats['shown'], wrong_shown=stats['wrong'], steered=stats['steered'], harm=harm)]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='Elicitation with anchoring')
    ap.add_argument('--dev-run', type=Path, required=True, help='run directory used to set score thresholds')
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--settings', nargs='+', default=['G1:3.87', 'G2'])
    ap.add_argument('--methods', nargs='+', required=True)
    ap.add_argument('--coverage', type=float, nargs='+', default=[0.25, 0.5])
    ap.add_argument('--anchoring', type=float, nargs='+', default=[0.0, 0.2])
    ap.add_argument('--workers', type=int, default=63)
    args = ap.parse_args(argv)
    if args.output.exists():
        print(f'{args.output} exists; output directories are never overwritten', file=sys.stderr)
        return 1
    cfg = json.loads((args.dev_run / 'config.json').read_text())
    dev = pd.read_csv(args.dev_run / 'points.csv.gz', low_memory=False)
    thr = thresholds(dev, args.methods, args.coverage)
    # Seeds need not be the dev run's: databases are resolved through the build cache with its plant config.
    from .data import build
    from .plant import PlantConfig
    plant_config = PlantConfig(**cfg['plant_config'])
    db_dirs = {str(s): str(build(cfg['sf'], s, plant_config, Path(cfg['data_root']))) for s in args.seeds}
    opts = dict(db_dirs=db_dirs, n_null=cfg['n_null'], gen=cfg['gen'], models_dir=cfg.get('models_dir'))
    settings = [(s, math.nan) if ':' not in s else ('G1', float(s.split(':')[1])) for s in args.settings]
    n = cfg['per_kind'] * 4
    specs = [(s, f, b, 'unique', i, m, c, a, thr[(m, c)]) for s in args.seeds for f, b in settings
             for i in range(n) for m in args.methods for c in args.coverage for a in args.anchoring]
    args.output.mkdir(parents=True)
    rows = []
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context('spawn')) as pool:
        for fut in as_completed([pool.submit(run_one, s, opts) for s in specs]):
            rows += fut.result()
    df = pd.DataFrame(rows)
    df.to_csv(args.output / 'elicit.csv', index=False)
    summary = df.groupby(['method', 'coverage', 'anchoring']).agg(
        sessions=('ended_early', 'size'), ended_early=('ended_early', 'mean'), steps_saved=('steps_saved', 'mean'),
        wrong_shown=('wrong_shown', 'mean'), steered=('steered', 'mean'), harm=('harm', 'mean')).round(3)
    (args.output / 'summary.md').write_text('# Elicitation with anchoring\n\n' + summary.to_string() + '\n')
    (args.output / 'config.json').write_text(json.dumps({**vars(args), 'thresholds': {f'{m}@{c}': t for (m, c), t in thr.items()}},
                                                        indent=1, default=str))
    print(summary.to_string())
    return 0


if __name__ == '__main__':
    sys.exit(main())
