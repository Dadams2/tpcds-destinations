"""Shallow destinations: plants described by one context predicate and one pattern predicate.

The process-model analysts (process_sim.py) reach destinations of one or two
predicates and never reach the 3-4 predicate plants of the reported benchmark.
A shallow database plants destinations with the same mechanism, kinds, gains
and context support as the narrow view, but each context is a single predicate
on a context attribute. Each plant's description (context AND pattern) is then
two predicates, so it can pass the scorer's significance test, which asks that
one predicate be over-represented within the rest of the description. A lone
predicate has no rest and can never pass it.

Only kinds with a one-predicate pattern are planted (structural, distributional,
join_only), 8 of each, so a shallow database has as many plants (24) as a
narrow one. Single-predicate contexts on different attributes always intersect,
so contexts may overlap by up to 5% of the smaller one; `recheck` confirms the
final oracle ranks.

The arms process_sim and run.py accept:

- whole: the narrow databases, targets are whole plants (3-4 predicates);
- shallow-1: shallow databases, every session starts inside a plant's context
  (directed sessions inside their target's), so the analyst needs one predicate;
- shallow-2: shallow databases, sessions start empty and need two predicates;
- shallow: shallow databases, each session is shallow-1 or shallow-2 with the
  probability that the profile's directed destinations have one predicate.

Undirected sessions start the same way as directed ones in each arm, so the
start state says nothing about whether a session has a target.

Shallow databases live under their own root (default data/tpcds_shallow) and
their cache key includes this file's hash, so the narrow databases and their
cache keys are untouched:

    python -m tpcds_destinations.shallow --seeds 0 1 2
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import logging
from pathlib import Path
from unittest import mock

from query_data_predictor.react_ida_gonogo import Atom
from . import data
from .plant import CONTEXT_ATTRIBUTES, PlantConfig, Planter

logger = logging.getLogger(__name__)

SHALLOW_ROOT = Path('data/tpcds_shallow')
SHALLOW_KINDS = ('structural', 'distributional', 'join_only')
ARMS = ('whole', 'shallow-1', 'shallow-2', 'shallow')
_SOURCE = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]


@dataclass(frozen=True)
class ShallowConfig(PlantConfig):
    per_kind: int = 8
    kinds: tuple = SHALLOW_KINDS
    max_overlap: float = 0.05
    context_size: int = 1
    shallow_source: str = _SOURCE  # part of the cache key


class ShallowPlanter(Planter):
    """A Planter whose contexts are one predicate on a context attribute."""

    def _draw_context(self):
        attrs = [a for a in CONTEXT_ATTRIBUTES if a in self.vocab.values]
        lo, hi = self.config.context_support
        for _ in range(self.config.context_attempts):
            a = str(self.rng.choice(attrs))
            atoms = [Atom(a, 'eq', str(self.rng.choice(self.vocab.values[a])))]
            m = self._mask(atoms)
            k = int(m.sum())
            if k < self.config.min_context_rows or not lo <= k / self.n <= hi:
                continue
            if any((m & c).sum() > self.config.max_overlap * min(k, c.sum()) for c in self.contexts):
                continue
            return atoms, m
        return None


def build_shallow(sf: float, seed: int, config: ShallowConfig = ShallowConfig(), root: Path = SHALLOW_ROOT) -> Path:
    """Build (or reuse) one shallow planted database, with data.build and the shallow planter."""
    with mock.patch.object(data, 'Planter', ShallowPlanter):
        return data.build(sf, seed, config, root)


def plant_validity(db_dir) -> dict:
    """Per plant: its depth, whether its description passes the scorer's significance test, and its
    final oracle rank."""
    from .backend import open_db
    _, scorer = open_db(str(db_dir))
    m = json.loads((Path(db_dir) / 'manifest.json').read_text())
    return {p.plant_id: dict(kind=p.kind, depth=len(p.atoms), valid=bool(scorer.valid(p.atoms)), rank=r)
            for p, r in zip(scorer.plants, m['final_oracle_ranks'])}


def _build_one(args) -> str:
    return str(build_shallow(*args))


def main(argv=None) -> int:
    import argparse
    from concurrent.futures import ProcessPoolExecutor
    ap = argparse.ArgumentParser(description='Build shallow planted TPC-DS databases')
    ap.add_argument('--sf', type=float, default=1.0)
    ap.add_argument('--seeds', type=int, nargs='+', required=True)
    ap.add_argument('--root', type=Path, default=SHALLOW_ROOT)
    ap.add_argument('--workers', type=int, default=4)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format='%(message)s')
    jobs = [(args.sf, s, ShallowConfig(), args.root) for s in args.seeds]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for path in pool.map(_build_one, jobs):
            v = plant_validity(path)
            print(path, f'valid {sum(x["valid"] for x in v.values())}/{len(v)}',
                  f'rank1 {sum(x["rank"] == 1 for x in v.values())}/{len(v)}')
    return 0


if __name__ == '__main__':
    import sys
    sys.exit(main())
