"""Shared loading for the post-hoc re-aggregations (review 1).

Read-only on every run directory. Nothing here runs a method, a generator or a database:
every number is re-aggregated from the stored per-prefix files (`points.csv.gz`).

Runs (held-out, each run once):
  1 corner   seeds 110-119  <main checkout>/artifacts/tpcds-dest-heldout2
  2 profile  seeds 180-189  <process-model worktree>/artifacts/gp-v2-heldout1/cells/*
  3 beta     seeds 190-199  <process-model worktree>/artifacts/gp-beta-heldout1/cells/*
  4 dials    seeds 200-209  <dials worktree>/artifacts/dials-heldout1/cells/*

Runs 2-4 are parsed with `tpcds_destinations.gp_eval.load_cell` (dials worktree) so that
booleans, the 'null' kind and the dial labels are read exactly as the published analysis
read them. A slim copy of the needed columns is cached as parquet in $POSTHOC_CACHE (a
temporary directory, not part of the artifact) to keep re-runs light.
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DIALS_WT = HERE.parents[1]  # the repository root
REPO = DIALS_WT
PM_WT = REPO
NOTES = REPO.parent / 'search-paper'

RUN1 = REPO / 'artifacts/tpcds-dest-heldout2'
RUN2 = PM_WT / 'artifacts/gp-v2-heldout1'
RUN3 = PM_WT / 'artifacts/gp-beta-heldout1'
RUN4 = DIALS_WT / 'artifacts/dials-heldout1'
RUN4_ANALYSIS = RUN4 / 'analysis-complete'  # not analysis/ (made with three cells missing)

CACHE = Path(os.environ.get('POSTHOC_CACHE', '/tmp/posthoc-review1-cache'))
BOOT, BOOT_SEED = 2000, 0
BETA_HAT = 3.87

KEEP = ['cell', 'seed', 'session', 'unit', 'kind', 'plant', 'arrived', 'arrival', 'n_steps', 'observed', 'method',
        'hitk', 'score1', 'n_cands', 'seconds', 'queries', 'll_evals', 'timeout', 'pool_size', 'scans',
        'rows_scanned', 'goal', 'hit_active', 'n_goals', 'n_switches', 'adopted', 'first_goal_step', 'end',
        'profile', 'arm', 'share', 'rationality', 'dials']
CATS = ['cell', 'kind', 'plant', 'method', 'goal', 'profile', 'arm', 'rationality', 'dials', 'end']


def _slim(p: pd.DataFrame) -> pd.DataFrame:
    p = p[[c for c in KEEP if c in p]].copy()
    for c in CATS:
        if c in p:
            p[c] = p[c].astype('category')
    return p


def load_gp_run(run: Path, name: str) -> pd.DataFrame:
    """All cells of a gp_eval-style run, one row per (session, prefix, method)."""
    f = CACHE / f'{name}.parquet'
    if f.exists():
        return pd.read_parquet(f)
    from tpcds_destinations.gp_eval import load_cell
    parts = []
    for d in sorted((run / 'cells').iterdir()):
        if not (d / 'points.csv.gz').exists():
            continue
        p = load_cell(d)
        p['cell'] = d.name
        parts.append(_slim(p))
        print(f'  read {d.name}: {len(p)} rows', flush=True)
    out = pd.concat(parts, ignore_index=True)
    for c in CATS:
        if c in out:
            out[c] = out[c].astype('category')
    CACHE.mkdir(parents=True, exist_ok=True)
    out.to_parquet(f, index=False)
    return out


RUN1_COLS = ['seed', 'family', 'beta', 'sharing', 'session', 'kind', 'plant', 'arrived', 'arrival', 'n_steps',
             'observed', 'steps_before', 'method', 'group', 'hitk', 'score1', 'n_cands', 'queries', 'seconds',
             'timeout']


def load_run1() -> pd.DataFrame:
    """Corner run points (search methods only). `kind` 'null' kept as a string, as run._prepare does."""
    f = CACHE / 'run1.parquet'
    if f.exists():
        return pd.read_parquet(f)
    p = pd.read_csv(RUN1 / 'points.csv.gz', usecols=RUN1_COLS, keep_default_na=False, na_values=[''],
                    low_memory=False)
    p = p[p.group == 'search'].drop(columns='group')
    for col in ('hitk', 'arrived', 'timeout'):
        p[col] = p[col].astype(str).str.lower().eq('true')
    p['kind'] = p.kind.fillna('null').astype(str)
    p['setting'] = p.family + np.where(p.family == 'G1', ' beta=' + p.beta.astype(str), '')
    p['unit'] = p.seed.astype(str) + ':' + p.session.astype(str)
    for c in ('family', 'sharing', 'kind', 'plant', 'method', 'setting'):
        p[c] = p[c].astype('category')
    CACHE.mkdir(parents=True, exist_ok=True)
    p.to_parquet(f, index=False)
    return p


def window(p: pd.DataFrame) -> pd.DataFrame:
    """gp_eval.window: >= 1 observed step and >= 2 steps before the end (arrival, else last step)."""
    end = np.where(p.arrived, p.arrival, p.n_steps)
    return p[(p.observed >= 1) & (end - p.observed >= 2)]


def session_boot(d: np.ndarray) -> tuple[float, float]:
    """gp_eval.paired's interval: session bootstrap of a mean (2,000 resamples, seed 0)."""
    d = np.asarray(d, dtype=float)
    rng = np.random.default_rng(BOOT_SEED)
    boots = d[rng.integers(len(d), size=(BOOT, len(d)))].mean(1)
    lo, hi = np.quantile(boots, [0.025, 0.975])
    return float(lo), float(hi)


def seed_boot(seeds: list, stat) -> tuple[float, float, int]:
    """Seed-level bootstrap: resample the seeds with replacement (2,000 resamples, seed 0) and
    recompute `stat(list_of_seeds)` (the pooled session mean on the resampled seeds; a seed drawn
    twice counts twice). Returns the 95% interval and the number of resamples where the
    statistic was undefined (dropped)."""
    seeds = list(seeds)
    rng = np.random.default_rng(BOOT_SEED)
    idx = rng.integers(len(seeds), size=(BOOT, len(seeds)))
    vals = np.array([stat([seeds[i] for i in row]) for row in idx], dtype=float)
    bad = int(np.isnan(vals).sum())
    lo, hi = np.nanquantile(vals, [0.025, 0.975])
    return float(lo), float(hi), bad


def md_table(df: pd.DataFrame, floatfmt: str = '{:+.3f}', formats: dict | None = None) -> str:
    formats = formats or {}
    cols = [str(c) for c in df.columns]
    lines = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for _, row in df.iterrows():
        cells = []
        for c, v in zip(df.columns, row):
            if v is None or (isinstance(v, (float, np.floating)) and np.isnan(v)):
                cells.append('')
            elif c in formats:
                cells.append(formats[c].format(v))
            elif isinstance(v, (float, np.floating)):
                cells.append(floatfmt.format(v))
            else:
                cells.append(str(v))
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)
