"""Explore-by-example baselines with the trajectory as implicit labels.

Every filter the analyst applied (not mistyped) is read as feedback: rows it
kept are positive and rows it removed from the previous display are
negative. Feedback from step t of an L-step prefix is weighted by 0.8^(L-t),
so recent steps count more. At most 500 positive and 500 negative rows are
sampled per step.

- `aide_tree` (after AIDE, Dimitriadou et al. SIGMOD 2014): a depth-4
  decision tree over vocabulary predicates, fitted on the weighted labels.
  Its positive leaves are the candidates, scored by purity x weighted support.
- `dsm_box` (after the dual-space model, Huang et al. PVLDB 2018, which
  assumes convex, conjunctive targets): for each attribute, the value that
  covers at least 90% of the weighted positives is kept as a predicate if it
  excludes at least some negatives. The resulting conjunction, and the
  conjunctions dropping one predicate, are the candidates.

Per-step samples and their predicate features are cached for the session, so
each prefix only labels its newest step.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from query_data_predictor.react_ida_gonogo import Atom
from .methods import Context, Scored, _clean, _dedupe, m_insight_context, tree_leaves
from .schema import description_mask

DECAY = 0.8
PER_STEP = 500


def _step_labels(ctx: Context, t: int):
    """(rows, labels, features) for step t, cached in the session's resources."""
    b, hist = ctx.backend, ctx.history
    step = hist[t]
    kept_d, prev_d = _clean(step.filters), _clean(hist[t - 1].filters)
    cache = ctx.resources.setdefault('_exemplar', {})
    key = (t, kept_d, prev_d)
    if key not in cache:
        kept = b.mask(kept_d)
        removed = b.mask(prev_d) & ~kept
        parts = []
        for mask, label, salt in ((kept, True, 1), (removed, False, 2)):
            rows = b.sample_mask(mask, 1000 * t + salt, PER_STEP)
            if len(rows):
                parts.append((rows, np.full(len(rows), label)))
        if parts:
            rows = pd.concat([r for r, _ in parts])
            y = np.concatenate([l for _, l in parts])
            X = np.column_stack([description_mask(rows, [a]) for a in b.atoms])
            cache[key] = (rows, y, X)
        else:
            cache[key] = None
    return cache[key]


def _labelled_rows(ctx: Context):
    hist = ctx.history
    L = len(hist) - 1
    frames, ys, ws, Xs = [], [], [], []
    for t in range(1, len(hist)):
        step = hist[t]
        if step.action_type != 'filter' or step.typo:
            continue
        got = _step_labels(ctx, t)
        if got is None:
            continue
        rows, y, X = got
        frames.append(rows)
        ys.append(y)
        Xs.append(X)
        ws.append(np.full(len(y), DECAY ** (L - t)))
    if not frames:
        return None
    y = np.concatenate(ys)
    if y.all() or not y.any():
        return None
    return pd.concat(frames), y, np.concatenate(ws), np.vstack(Xs)


def m_aide_tree(ctx: Context, k: int) -> list[Scored]:
    from sklearn.tree import DecisionTreeClassifier

    data = _labelled_rows(ctx)
    if data is None:
        return m_insight_context(ctx, k)
    _, y, w, X = data
    atoms = ctx.backend.atoms
    tree = DecisionTreeClassifier(max_depth=4, min_samples_leaf=5, random_state=0).fit(X, y, sample_weight=w)
    leaves = tree_leaves(tree, atoms)
    return _dedupe(leaves, k) or m_insight_context(ctx, k)


def m_dsm_box(ctx: Context, k: int) -> list[Scored]:
    data = _labelled_rows(ctx)
    if data is None:
        return m_insight_context(ctx, k)
    rows, y, w, _ = data
    b = ctx.backend
    pos_w, neg_w = w * y, w * ~y
    box = []
    for c in b.cat:
        col = rows[c].astype(object).to_numpy()
        vals, inv = np.unique(col.astype(str), return_inverse=True)
        share = np.bincount(inv, weights=pos_w, minlength=len(vals)) / max(pos_w.sum(), 1e-9)
        top = int(np.argmax(share))
        if share[top] < 0.9 or vals[top] in ('nan', 'None'):
            continue
        neg_in = np.bincount(inv, weights=neg_w, minlength=len(vals))[top] / max(neg_w.sum(), 1e-9)
        if neg_in < 0.99:  # the predicate must exclude some negatives
            box.append((Atom(c, 'eq', str(vals[top])), float(share[top] - neg_in)))
    if not box:
        return m_insight_context(ctx, k)
    box.sort(key=lambda x: -x[1])
    full = tuple(a for a, _ in box)
    score = float(np.mean([s for _, s in box]))
    cands = [(full, score)]
    for i in range(len(full)):
        rest = full[:i] + full[i + 1:]
        if rest:
            cands.append((rest, score * 0.5))
    return _dedupe(cands, k)
