"""Whole-database search baselines over descriptions.

Each method takes the session prefix (steps so far), the backend (no plant
information) and other sessions' endpoints, and returns up to k candidates,
best first. A candidate is (description, score), where a description is a
tuple of atoms and the score is the method's own confidence (higher is more
confident). Scores are comparable within a method, not across methods; they
drive the abstention and elicitation metrics.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
import json
import os

import numpy as np

from query_data_predictor.react_ida_gonogo import Atom
from .backend import Backend
from .plant import CONTEXT_ATTRIBUTES, JOIN_ONLY_ATTRIBUTES, STRUCTURAL_ATTRIBUTES, TAIL_MEASURE
from .schema import BY_NAME, atom_sql, description_mask
from .trajectories import Step

Description = tuple[Atom, ...]
Scored = tuple[Description, float]


@dataclass
class Context:
    backend: Backend
    history: list[Step]
    crowd: list[Description]
    rng: np.random.Generator
    # Generator settings, given only to oracle variants (e.g. goal_recog_matched).
    oracle_gen: dict | None = None
    # Shared resources (trained sequence models, LLM proposer), set by the runner.
    resources: dict = field(default_factory=dict)

    @property
    def current(self) -> Description:
        return self.history[-1].filters if self.history else ()


def _norm(atoms) -> Description:
    return tuple(sorted(set(atoms), key=lambda a: (a.field, a.op, a.term)))


def _dedupe(cands: list[Scored], k: int) -> list[Scored]:
    out, seen = [], set()
    for d, s in cands:
        d = _norm(d)
        if d in seen or not d:
            continue
        seen.add(d)
        out.append((d, float(s)))
        if len(out) == k:
            break
    return out


def _clean(atoms) -> Description:
    return tuple(a for a in atoms if not a.term.startswith('~') and a.term != '1e18')


def _refine(ctx: Context, weights: dict[Atom, float], k: int, base: Description | None = None) -> list[Scored]:
    base = _clean(ctx.current) if base is None else base
    fixed = {a.field for a in base}
    ranked = sorted(((w, a) for a, w in weights.items() if w > 0 and a.field not in fixed),
                    key=lambda x: (-x[0], x[1].field, x[1].term))
    return _dedupe([(tuple(base) + (a,), w) for w, a in ranked], k)


def m_random(ctx: Context, k: int) -> list[Scored]:
    atoms = ctx.backend.atoms
    picks = ctx.rng.choice(len(atoms), size=min(4 * k, len(atoms)), replace=False)
    return _refine(ctx, {atoms[i]: 1.0 + 1e-6 * j for j, i in enumerate(picks)}, k)


def m_current(ctx: Context, k: int) -> list[Scored]:
    cur = _clean(ctx.current)
    return [(_norm(cur), 1.0)] if cur else []


def m_crowd(ctx: Context, k: int) -> list[Scored]:
    counts: dict[Description, int] = defaultdict(int)
    for d in ctx.crowd:
        if d:
            counts[_norm(d)] += 1
    total = max(sum(counts.values()), 1)
    ranked = sorted(counts.items(), key=lambda x: (-x[1], str(x[0])))[:k]
    return [(d, n / total) for d, n in ranked]


_GLOBAL_CACHE: dict[str, list] = {}


def global_insights(backend: Backend, limit: int = 50) -> list[Scored]:
    """History-free subgroup search over (two context atoms) -> one pattern atom.

    Generous by design: it is told which attributes the planter uses for
    contexts and patterns. Scores each triple by weighted relative accuracy,
    WRAcc = P(C) * (P(p | C) - P(p)), the standard subgroup-discovery quality,
    with at least 40 rows in C. Computed once per database and cached on disk.
    """
    key = str(backend.db_dir)
    if key in _GLOBAL_CACHE:
        return _GLOBAL_CACHE[key]
    path = backend.db_dir / 'global_insights_wracc.json'
    if path.exists():
        data = json.loads(path.read_text())
        out = [(tuple(Atom(**a) for a in d), s) for d, s in data]
        _GLOBAL_CACHE[key] = out
        return out
    ctx_attrs = [a for a in CONTEXT_ATTRIBUTES if a in backend.vocab.values]
    upper = sorted(backend.vocab.thresholds.get(TAIL_MEASURE, []))[-3:]  # tails: the top three thresholds
    patterns = [a for a in backend.atoms if a.field in STRUCTURAL_ATTRIBUTES + JOIN_ONLY_ATTRIBUTES
                or (a.field == TAIL_MEASURE and a.op == 'ge' and float(a.term) in upper)]
    base = {p: backend.global_counts.get(p, 0) / backend.n for p in patterns}
    sums = ', '.join(f'count(*) FILTER (WHERE {atom_sql(p)})' for p in patterns)
    found = []
    for i, a1 in enumerate(ctx_attrs):
        for a2 in ctx_attrs[i + 1:]:
            if BY_NAME[a1].table == BY_NAME[a2].table:
                continue
            rows = backend.sql(f'SELECT {a1}, {a2}, count(*), {sums} FROM facts '
                               f'WHERE {a1} IS NOT NULL AND {a2} IS NOT NULL GROUP BY ALL HAVING count(*) >= 40')
            for r in rows:
                n = r[2]
                for p, k_ in zip(patterns, r[3:]):
                    score = n / backend.n * (k_ / n - base[p])
                    if score > 0:
                        found.append(((Atom(a1, 'eq', str(r[0])), Atom(a2, 'eq', str(r[1])), p), float(score)))
    found.sort(key=lambda x: (-x[1], str(x[0])))
    out = found[:limit]
    tmp = path.with_suffix(f'.{os.getpid()}.tmp')
    tmp.write_text(json.dumps([[[a.__dict__ for a in d], s] for d, s in out]))
    os.replace(tmp, path)
    _GLOBAL_CACHE[key] = out
    return out


def m_insight_global(ctx: Context, k: int) -> list[Scored]:
    return _dedupe(global_insights(ctx.backend), k)


def m_insight_context(ctx: Context, k: int) -> list[Scored]:
    return _refine(ctx, ctx.backend.deviation(_clean(ctx.current)), k)


def _attended(history: list[Step], decay: float, window: int | None) -> dict[str, float]:
    att: dict[str, float] = defaultdict(float)
    recent = history[-window:] if window else history
    for age, step in enumerate(reversed(recent)):
        w = decay ** age
        if step.field:
            att[step.field] += w
        for g in step.grouping:
            att[g] += 0.5 * w
    return att


def m_predicate_relax(ctx: Context, k: int) -> list[Scored]:
    """Refine on attributes the last three actions touched, or drop one current filter."""
    att = _attended(ctx.history, decay=0.6, window=3)
    dev = ctx.backend.deviation(_clean(ctx.current))
    ranked = sorted(dev, key=lambda a: -dev[a])
    salience = {a: 1 - i / max(len(ranked), 1) for i, a in enumerate(ranked)}
    weights = {a: att.get(a.field, 0.0) * (0.5 + salience[a]) for a in dev if dev[a] > 0}
    cands = list(_refine(ctx, weights, k))
    cur = _clean(ctx.current)
    for i in range(len(cur)):
        rest = cur[:i] + cur[i + 1:]
        if rest:
            cands.append((rest, 0.3))
    if cur:
        cands.append((cur, 0.2))
    # Refinements first, then relaxations, then the current display (the original order).
    return _dedupe(cands, k)


def m_attention_belief(ctx: Context, k: int) -> list[Scored]:
    """P(attribute | whole history), smoothed, times in-context deviation of the refinement."""
    att = _attended(ctx.history, decay=0.8, window=None)
    fields = sorted({a.field for a in ctx.backend.atoms})
    prior = {f: 0.5 + att.get(f, 0.0) for f in fields}
    z = sum(prior.values())
    dev = ctx.backend.deviation(_clean(ctx.current))
    return _refine(ctx, {a: prior[a.field] / z * d for a, d in dev.items()}, k)


def _negate(a: Atom) -> Atom:
    return Atom(a.field, {'eq': 'ne', 'ne': 'eq', 'ge': 'lt', 'lt': 'ge'}[a.op], a.term)


def tree_leaves(tree, atoms: list[Atom]) -> list[Scored]:
    """Positive leaves of a fitted binary tree over atom features, as descriptions."""
    t = tree.tree_
    classes = list(tree.classes_)
    out = []

    def walk(node, path):
        if t.children_left[node] == -1:
            if True in classes or 1 in classes:
                pos = classes.index(True) if True in classes else classes.index(1)
                value = t.value[node][0]
                purity = value[pos] / value.sum()
                if purity >= 0.5 and path:
                    out.append((tuple(path), float(purity * t.n_node_samples[node])))
            return
        a = atoms[t.feature[node]]
        walk(t.children_left[node], path + [_negate(a)])  # feature <= 0.5: atom false
        walk(t.children_right[node], path + [a])

    walk(0, [])
    out.sort(key=lambda c: -c[1])
    return out


def m_implicit_labels(ctx: Context, k: int) -> list[Scored]:
    """Explore-by-example from one step (kept for continuity; see exemplar.aide_tree).

    Rows kept by the latest filter are positives and rows it removed from the
    previous display are negatives (samples of at most 2000 each). A depth-3
    tree over vocabulary atoms generalises them; its positive leaves, as
    descriptions over the whole table, are the candidates.
    """
    from sklearn.tree import DecisionTreeClassifier
    import pandas as pd

    hist = ctx.history
    last = next((i for i in range(len(hist) - 1, 0, -1)
                 if hist[i].action_type == 'filter' and not hist[i].typo), None)
    if last is None:
        return m_insight_context(ctx, k)
    pos_d, prev_d = _clean(hist[last].filters), _clean(hist[last - 1].filters)
    b = ctx.backend
    pos_m = b.mask(pos_d)
    pos = b.sample_mask(pos_m, 11, 2000)
    neg = b.sample_mask(b.mask(prev_d) & ~pos_m, 12, 2000)
    if pos.empty or neg.empty:
        return m_insight_context(ctx, k)
    rows = pd.concat([pos, neg])
    y = np.r_[np.ones(len(pos), bool), np.zeros(len(neg), bool)]
    X = np.column_stack([description_mask(rows, [a]) for a in b.atoms])
    tree = DecisionTreeClassifier(max_depth=3, random_state=0).fit(X, y)
    return _dedupe(tree_leaves(tree, b.atoms), k)


METHODS = {
    'random': m_random,
    'current': m_current,
    'crowd': m_crowd,
    'insight_global': m_insight_global,
    'insight_context': m_insight_context,
    'predicate_relax': m_predicate_relax,
    'attention_belief': m_attention_belief,
    'implicit_labels': m_implicit_labels,
}
TRAJECTORY_METHODS = ['insight_context', 'predicate_relax', 'attention_belief', 'implicit_labels']
REFERENCE_METHODS = ['current', 'crowd', 'insight_global']
