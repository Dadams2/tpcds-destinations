"""Run the TPC-DS destination benchmark: build planted databases, simulate sessions, score methods.

Units of work are sessions. A block is all sessions sharing (seed, generator,
sharing condition); each session sees the endpoints of the other sessions in
its block as its crowd. For every prefix before arrival (or every prefix, if
the session never arrives), each search method proposes up to K scored
descriptions. They are scored by Jaccard with the target's rows over the
whole table, classified as target / valid non-target / invalid, and used to
rank a v2-style evaluation panel. The v2 in-result rankers observe each
displayed result and rank the same panel.

LLM methods (registry.SPARSE) run only on a seeded subsample of sessions and
at fixed fractions of the trajectory, because they call an external model.

Targets are planted, so this tests search given a trajectory model; it says
nothing about how real analysts behave.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict
from functools import lru_cache
import gzip
import hashlib
import json
import logging
import math
import multiprocessing
import os
from pathlib import Path
import signal
import sys
import time

import numpy as np
import pandas as pd

from query_data_predictor.destination_benchmark import make_model
from .backend import open_db
from .data import build
from .methods import Context, global_insights
from .plant import PlantConfig
from .recognition import EVALS
from .registry import DEFAULT, GROUP, METHODS, NEEDS_MODELS, ORACLE, SPARSE
from .schema import BY_NAME, description_mask
from .policies import POLICIES, Env
from .trajectories import GenConfig, Simulator, block_targets

logger = logging.getLogger(__name__)

TOP_K = 5
HIT = 0.5
PANEL_K = 10
CALL_TIMEOUT = 60
RANKERS = ['mdi', 'competing_models', 'value_profile', 'predicate_match', 'recurrence', 'frequency', 'random']
BETAS = [0.0, 1.0, 2.0, 3.0, 3.87, 4.0, 6.0, math.inf]
FRACTIONS = (0.1, 0.3, 0.5, 0.7)
GL_MAX_STEPS = 25


def _alarm(signum, frame):
    raise TimeoutError(f'Per-call timeout ({CALL_TIMEOUT} seconds)')


def gen_settings(betas, families) -> list[tuple[str, float]]:
    out = []
    if 'G1' in families:
        out += [('G1', float(b)) for b in betas]
    for fam in ('G2', 'G3', 'G4', 'GL', 'GP', 'GR'):  # families without a beta
        if fam in families:
            out.append((fam, math.nan))
    return out


def _code(x) -> int:
    return int(hashlib.sha256(str(x).encode()).hexdigest()[:8], 16)


@lru_cache(maxsize=64)
def simulate_block(db_dir: str, seed: int, family: str, beta: float, sharing: str, n_null: int,
                   gen_json: str) -> tuple:
    backend, scorer = open_db(db_dir)
    gen = json.loads(gen_json)
    process = {k: gen.pop(k) for k in list(gen) if k.startswith('process_')}
    if family == 'GP':  # process-model analysts (process_sim.py): they decide which sessions have a target
        from .process_sim import gp_block
        return gp_block(backend, scorer, seed, sharing, n_null, process)
    env = None
    if family in POLICIES:
        env = Env(backend)
        if family == 'GL':  # the LLM analyst: cached per database, sessions capped at GL_MAX_STEPS
            from .llm import DEFAULT_CMD, Caller
            env.llm = Caller(gen.pop('llm_cmd', None) or DEFAULT_CMD, Path(db_dir) / 'llm_analyst')
            gen['max_steps'] = min(gen.get('max_steps', GL_MAX_STEPS), GL_MAX_STEPS)
    gen.pop('llm_cmd', None)
    gen = GenConfig(**{**gen, 'family': family, 'beta': beta})
    sim = Simulator(backend.atoms, scorer.jaccard, seed, env=env)
    targets = block_targets(scorer.plants, sharing, n_null, [seed, _code(sharing), 1])
    return tuple(sim.run(f'{i:02d}', p, gen, [seed, _code(family), _code(beta), _code(sharing), i])
                 for i, p in enumerate(targets))


@lru_cache(maxsize=2)
def _llm_caller(command: str, cache_dir: str):
    from .llm import Caller
    return Caller(command, Path(cache_dir))


def _query_dict(filters) -> dict:
    out = {}
    for a in filters:
        if BY_NAME[a.field].numeric:
            out[a.field] = ('>', float(a.term)) if a.op == 'ge' else ('<', float(a.term))
        else:
            out[a.field] = a.term
    return out


def _panel_precision(panel: pd.DataFrame, ext: set, descs) -> float:
    if panel is None:
        return math.nan
    order = np.full(len(panel), len(descs), dtype=float)
    for rank, d in reversed(list(enumerate(descs))):
        order[description_mask(panel, d)] = rank
    idx = np.argsort(order, kind='stable')[:PANEL_K]
    return float(np.mean([panel.index[i] in ext for i in idx]))


def sparse_prefixes(arrival: int | None, last: int, fractions=FRACTIONS) -> set[int]:
    span = arrival if arrival is not None else last
    return {min(max(1, round(f * span)), last) for f in fractions}


def run_session(spec: tuple, opts: dict) -> list[dict]:
    logging.basicConfig(level=logging.ERROR)
    seed, family, beta, sharing, idx = spec
    db_dir = opts['db_dirs'][str(seed)]
    backend, scorer = open_db(db_dir)
    sessions = simulate_block(db_dir, seed, family, beta, sharing, opts['n_null'], json.dumps(opts['gen']))
    sess = sessions[idx]
    crowd = [o.endpoint for j, o in enumerate(sessions) if j != idx]
    plant = sess.plant
    rng_seed = [seed, _code(family), _code(beta), _code(sharing), idx]
    if plant is not None:
        panel, ext = scorer.panel(plant, seed=_code(rng_seed) % 100000)
        exclude = tuple(int(i) for i in panel.index)
    else:
        panel, ext, exclude = None, set(), ()
    last = sess.arrival - 1 if sess.arrival is not None else len(sess.steps) - 1
    base = dict(seed=seed, family=family, beta=beta, sharing=sharing, session=idx,
                kind=plant.kind if plant else 'null', plant=plant.plant_id if plant else '',
                arrived=sess.arrival is not None, arrival=sess.arrival if sess.arrival is not None else -1,
                n_steps=len(sess.steps) - 1,
                improving=_improving_share(sess))
    targets = [tuple(plant.atoms)] if plant else [tuple(p.atoms) for p in scorer.plants]
    dial = _dial_session(sess) if 'process_dials' in opts['gen'] else None
    if dial is not None:
        base.update(dial['session'])
    columns = backend.cat + backend.num
    schema = {'columns': columns, 'numeric': backend.num,
              'cardinality': {**{c: len(backend.vocab.values[c]) for c in backend.cat}, **{c: 5 for c in backend.num}}}
    rankers = {}
    for name in (opts['rankers'] if family in opts.get('ranker_families', ['G2']) else []):
        try:
            rankers[name] = make_model(name, seed, schema=schema)
        except Exception as exc:  # noqa: BLE001
            logger.error('ranker %s failed to build: %s', name, exc)
    resources = {'models_dir': opts.get('models_dir'), 'family': family}
    if opts.get('llm_cmd'):
        resources['llm'] = _llm_caller(opts['llm_cmd'], opts['llm_cache'])
    oracle_resources = {**resources, 'oracle_plant': plant}
    oracle_gen = {'family': family, 'beta': beta, 'tau': opts['gen'].get('tau', 10.0)}
    if family == 'GR':  # the row-overlap analyst's own move rule (policies.row_overlap)
        oracle_gen.update(row_beta=opts['gen']['row_beta'], row_gain=opts['gen']['row_gain'])
    key = lambda s: (int(s[0]), s[1], repr(float(s[2])), s[3], int(s[4]))  # NaN beta (G2) must compare equal
    in_llm_sample = key(spec) in {key(s) for s in opts.get('llm_sessions', [])}
    llm_prefixes = sparse_prefixes(sess.arrival, last) if in_llm_sample else set()
    dead: set[str] = set()
    signal.signal(signal.SIGALRM, _alarm)
    records = []
    seen: set[int] = set()
    for L in range(last + 1):
        step = sess.steps[L]
        if L > 0:
            rows = backend.sample(tuple(a for a in step.filters), seed=_code(rng_seed + [L]) % 100000,
                                  exclude=exclude)
            seen.update(int(i) for i in rows.index)
            frame = rows[columns]
            for name, model in rankers.items():
                if name in dead:
                    continue
                signal.alarm(CALL_TIMEOUT)
                try:
                    model.observe(frame, _query_dict(step.filters))
                except Exception:  # noqa: BLE001
                    dead.add(name)
                finally:
                    signal.alarm(0)
        point = dict(base, observed=L,
                     steps_before=(sess.arrival - L) if sess.arrival is not None else -1,
                     fraction=L / sess.arrival if sess.arrival else (L / max(last, 1)))
        all_descs, owners, results = [], [], {}
        for name in opts['methods']:
            if name in SPARSE and L not in llm_prefixes:
                continue
            ctx = Context(backend, list(sess.steps[:L + 1]), crowd, np.random.default_rng(rng_seed + [L]),
                          oracle_gen=oracle_gen if name in ORACLE else None,
                          resources=oracle_resources if name in ORACLE else resources)
            ctx.resources.pop('_pool', None)
            before = backend.cost.queries
            evals_before = EVALS[0]
            t = time.perf_counter()
            signal.alarm(CALL_TIMEOUT)
            try:
                cands = METHODS[name](ctx, TOP_K)[:TOP_K]
                timed_out = False
            except TimeoutError:
                cands, timed_out = [], True
            except Exception as exc:  # noqa: BLE001 - one method's failure must not stop the sweep
                logger.error('method %s failed on %s at %d: %r', name, spec, L, exc)
                cands, timed_out = [], True
            finally:
                signal.alarm(0)
            results[name] = (backend.cost.queries - before, time.perf_counter() - t, timed_out, cands,
                             EVALS[0] - evals_before, ctx.resources.pop('_pool', None))
            all_descs += [d for d, _ in cands]
            owners += [name] * len(cands)
        js = np.zeros((len(targets), len(all_descs)))
        for ti, target in enumerate(targets):
            js[ti] = scorer.jaccard(all_descs, target)
        if dial is not None:  # the dials' goals and the accepted state (gp_eval)
            gj = np.zeros((len(dial['goals']), len(all_descs)))
            for gi, g in enumerate(dial['goals']):
                gj[gi] = scorer.jaccard(all_descs, tuple(g.atoms))
            sj = np.asarray(scorer.jaccard(all_descs, dial['accepted'])) if dial['accepted'] else None
            act = dial['active'](L)
        for name, (queries, seconds, timed_out, cands, ll_evals, pool) in results.items():
            mine = [i for i, o in enumerate(owners) if o == name]
            per = js[:, mine].max(axis=0) if mine else np.zeros(0)
            j1 = float(per[0]) if len(per) else 0.0
            jk = float(per.max()) if len(per) else 0.0
            descs = [d for d, _ in cands]
            valid = [bool(per[i] < HIT and scorer.valid(d)) for i, d in enumerate(descs)]
            rec = dict(point, method=name, group='search', role=GROUP[name], j1=j1, jk=jk,
                       hitk=jk >= HIT, hit1=j1 >= HIT, score1=float(cands[0][1]) if cands else math.nan,
                       n_cands=len(cands), n_target=int((per >= HIT).sum()), n_valid=int(sum(valid)),
                       p10=_panel_precision(panel, ext, descs), queries=queries, seconds=seconds,
                       ll_evals=ll_evals, timeout=timed_out,
                       top1=' AND '.join(f'{a.field} {a.op} {a.term}' for a in descs[0]) if descs else '')
            if dial is not None:
                pg = gj[:, mine].max(axis=1) if mine else np.zeros(len(dial['goals']))
                rec.update(goal=dial['goals'][act].plant_id if act is not None else '',
                           hit_active=bool(pg[act] >= HIT) if act is not None else math.nan,
                           hit_final=bool(pg[-1] >= HIT) if len(pg) else math.nan,
                           hit_any=bool((pg >= HIT).any()) if len(pg) else math.nan,
                           hit_sat=bool(sj[mine].max() >= HIT) if sj is not None and mine else
                           (False if sj is not None else math.nan))
            if pool is not None:
                rec.update(_pool_fields(pool, scorer, targets[0] if plant is not None else None))
            if L == last and plant is not None and descs:
                best = descs[int(np.argmax(js[0, mine]))]
                rec['unseen_recall'] = scorer.unseen_recall(best, targets[0], seen)
            records.append(rec)
        for name, model in rankers.items():
            p10 = math.nan
            if panel is not None and name not in dead:
                signal.alarm(CALL_TIMEOUT)
                try:
                    selected = model.rank(panel[columns], PANEL_K)
                    p10 = float(np.mean([i in ext for i in selected.index[:PANEL_K]])) if len(selected) else 0.0
                except Exception:  # noqa: BLE001
                    dead.add(name)
                finally:
                    signal.alarm(0)
            records.append(dict(point, method=name, group='ranker', role='ranker', p10=p10, timeout=name in dead))
    return records


def _dial_session(sess) -> dict:
    """Goals of a session with behaviour dials (dials.py): the distinct plants it pursued, in order
    of first pursuit (the final goal last), which one is active after each observed step, the
    state a stop rule accepted, and session-level fields for the points."""
    order: list = []
    for _, p in sess.goals:
        order = [q for q in order if q.plant_id != p.plant_id] + [p]
    if sess.goals:  # the final goal last
        last = sess.goals[-1][1]
        order = [q for q in order if q.plant_id != last.plant_id] + [last]
    index = {p.plant_id: i for i, p in enumerate(order)}
    changes = [(t, index[p.plant_id]) for t, p in sess.goals]

    def active(L):
        cur = None
        for t, i in changes:
            if t <= L:
                cur = i
        return cur
    accepted = tuple(sess.steps[sess.satisfied_at].filters) if sess.satisfied_at is not None else ()
    kinds = [e[1] for e in sess.events]
    session = dict(n_goals=len(sess.goals), n_switches=kinds.count('switch'), adopted=kinds.count('adopt') > 0,
                   n_noticed=kinds.count('noticed'), satisfied_at=sess.satisfied_at if sess.satisfied_at is not None
                   else -1, end=sess.end, first_goal_step=sess.goals[0][0] if sess.goals else -1)
    return dict(goals=order, active=active, accepted=accepted, session=session)


def _pool_fields(pool: dict, scorer, target) -> dict:
    """Did the recogniser's whole candidate pool contain the destination, and at what rank?"""
    out = dict(pool_size=len(pool['goals']), scans=pool['scans'], rows_scanned=pool['rows'],
               p_null=pool.get('p_null', 0.0))
    if target is not None:
        j = np.asarray(scorer.jaccard(pool['goals'], target)) if pool['goals'] else np.zeros(0)
        hit = np.flatnonzero(j >= HIT)
        out.update(pool_recall=bool(len(hit)), pool_rank=int(hit[0]) if len(hit) else -1,
                   pool_best_j=float(j.max()) if len(j) else 0.0)
    return out


def _improving_share(sess) -> float:
    """Share of non-noise steps that reduced the distance to the target (realised directedness)."""
    if sess.plant is None:
        return math.nan
    target = {a.field: a for a in sess.plant.atoms}

    def dist(filters):
        s = {a.field: a for a in filters}
        return sum(1 for f, t in target.items() if s.get(f) != t) + sum(1 for f, a in s.items() if target.get(f) != a)

    moves = [(a, b) for a, b in zip(sess.steps, sess.steps[1:]) if not b.typo and b.action_type in ('filter', 'relax')]
    if not moves:
        return math.nan
    return float(np.mean([dist(b.filters) < dist(a.filters) for a, b in moves]))


# ------------------------------------------------------------------ summary

def _prepare(points: pd.DataFrame) -> pd.DataFrame:
    p = points.assign(kind=points.kind.fillna('null'))  # read_csv turns the label 'null' into NaN
    for col in ('hitk', 'hit1', 'arrived'):
        if col in p:
            p[col] = p[col].replace({'True': 1.0, 'False': 0.0}).astype(float)
    p['arrived'] = p.arrived.astype(bool)
    if 'role' not in p:
        p['role'] = np.where(p.group == 'ranker', 'ranker', p.method.map(GROUP).fillna('trajectory'))
    p['setting'] = p.family + np.where(p.family == 'G1', ' beta=' + p.beta.astype(str), '')
    p['slice'] = np.select(
        [p.observed == 0, ~p.arrived, p.steps_before == 1, p.steps_before == 2, p.steps_before >= 3],
        ['no history', 'never arrives', '1 before', '2 before', '3+ before'], 'other')
    return p


def summarise(points: pd.DataFrame, methods: list[str]) -> tuple[pd.DataFrame, list[str]]:
    p = _prepare(points)
    p = p[p.kind != 'null']
    rows = []
    for (sharing, setting, slice_, group, method), g in p.groupby(['sharing', 'setting', 'slice', 'group', 'method']):
        per = g.groupby(['seed', 'session'])[['hitk', 'jk', 'p10']].mean(numeric_only=True)
        rows.append(dict(sharing=sharing, setting=setting, slice=slice_, group=group, method=method,
                         sessions=len(per), hitk=per.hitk.mean() if 'hitk' in per else math.nan,
                         jk=per.jk.mean() if 'jk' in per else math.nan, p10=per.p10.mean()))
    table = pd.DataFrame(rows)
    return table, verdicts(p)


def verdicts(p: pd.DataFrame) -> list[str]:
    """The TPC-DS v1 rule: best trajectory vs best reference method, unique sessions, >= 2 steps before arrival."""
    from scipy.stats import wilcoxon
    lines = []
    early = p[(p.sharing == 'unique') & (p.group == 'search') & p.arrived & (p.steps_before >= 2) & (p.observed >= 1)]
    for setting, g in early.groupby('setting'):
        per = g.groupby(['seed', 'session', 'method']).hitk.mean().unstack()
        refs = [m for m in per if GROUP.get(m) == 'reference']
        traj = [m for m in per if GROUP.get(m) == 'trajectory' and per[m].notna().sum() > 0.8 * len(per)]
        if not refs or not traj or per.empty:
            continue
        best_ref = max(refs, key=lambda m: per[m].mean())
        best_traj = max(traj, key=lambda m: per[m].mean())
        gap = per[best_traj].mean() - per[best_ref].mean()
        d = (per[best_traj] - per[best_ref]).dropna()
        pval = float(wilcoxon(d[d != 0]).pvalue) if (d != 0).sum() > 0 else 1.0
        lines.append(f'{setting}: n={len(per)} sessions; best trajectory {best_traj} {per[best_traj].mean():.2f} vs '
                     f'best reference {best_ref} {per[best_ref].mean():.2f} (gap {gap:+.2f}, p={pval:.3g}); '
                     f'signal {"PASS" if gap >= 0.10 and pval < 0.05 else "FAIL"}')
    return lines


def by_fraction(p: pd.DataFrame, bins=(0.1, 0.3, 0.5, 0.7, 0.9)) -> pd.DataFrame:
    """hit@K at the prefix nearest each fraction of the trajectory before arrival (arrived sessions)."""
    q = p[(p.group == 'search') & p.arrived & (p.kind != 'null') & (p.observed >= 1)].copy()
    rows = []
    for (setting, method, seed, sess), g in q.groupby(['setting', 'method', 'seed', 'session']):
        for b in bins:
            i = (g.fraction - b).abs().idxmin()
            rows.append(dict(setting=setting, method=method, bin=b, hitk=g.loc[i, 'hitk']))
    if not rows:
        return pd.DataFrame()
    return pd.DataFrame(rows).groupby(['setting', 'method', 'bin']).hitk.mean().unstack('bin')


def by_directedness(p: pd.DataFrame, edges=(0, 0.2, 0.4, 0.6, 0.8, 1.01)) -> pd.DataFrame:
    """hit@K at >= 2 steps before arrival (or any prefix, if never arrived), by realised directedness."""
    q = p[(p.group == 'search') & (p.kind != 'null') & (p.observed >= 1) & (p.family == 'G1')
          & ((p.steps_before >= 2) | ~p.arrived)].copy()
    q['dir_bin'] = pd.cut(q.improving, edges, right=False)
    per = q.groupby(['dir_bin', 'method', 'seed', 'family', 'beta', 'sharing', 'session'], observed=True).hitk.mean()
    return per.groupby(['method', 'dir_bin'], observed=True).mean().unstack('dir_bin')


def risk_coverage(p: pd.DataFrame, coverages=(0.25, 0.5, 1.0)) -> pd.DataFrame:
    """Selective hit@K when a method answers only on its most confident prefixes.

    Pool: unique sessions, >= 2 steps before arrival. Thresholds on score1 are set
    per method on this pool; the null false-destination rate is the share of null
    prefixes whose score clears the same threshold (an answer when there is no
    destination).
    """
    pool = p[(p.group == 'search') & (p.sharing == 'unique') & (p.kind != 'null') & p.arrived
             & (p.steps_before >= 2) & (p.observed >= 1)]
    nulls = p[(p.group == 'search') & (p.sharing == 'unique') & (p.kind == 'null') & (p.observed >= 1)]
    rows = []
    for method, g in pool.groupby('method'):
        g = g.dropna(subset=['score1'])
        if g.empty:
            continue
        order = g.sort_values('score1', ascending=False, kind='stable')
        hits = order.hitk.to_numpy()
        cum = np.cumsum(hits) / np.arange(1, len(hits) + 1)
        row = dict(method=method, n=len(g), aurc=float(np.mean(1 - cum)))
        nm = nulls[nulls.method == method].score1.dropna()
        for c in coverages:
            k = max(1, int(round(c * len(hits))))
            thr = order.score1.iloc[k - 1]
            row[f'sel_hit@{int(c * 100)}%'] = float(cum[k - 1])
            row[f'null_false@{int(c * 100)}%'] = float((nm >= thr).mean()) if len(nm) else math.nan
        rows.append(row)
    return pd.DataFrame(rows).set_index('method') if rows else pd.DataFrame()


def candidate_classes(p: pd.DataFrame) -> pd.DataFrame:
    """Share of top-K candidates that hit the target, are a valid but different pattern, or neither."""
    q = p[(p.group == 'search') & (p.sharing == 'unique') & (p.kind != 'null') & p.arrived
          & (p.steps_before >= 2) & (p.observed >= 1) & (p.n_cands > 0)]
    agg = q.groupby('method')[['n_target', 'n_valid', 'n_cands']].sum()
    return pd.DataFrame({'target': agg.n_target / agg.n_cands, 'valid_non_target': agg.n_valid / agg.n_cands,
                         'invalid': 1 - (agg.n_target + agg.n_valid) / agg.n_cands})


def elicitation(p: pd.DataFrame, coverages=(0.25, 0.5, 1.0)) -> pd.DataFrame:
    """Post-hoc elicitation without anchoring: show the candidates when score1 clears the threshold.

    The session ends at the first shown prefix with a hit (the analyst accepts).
    Reports the share of arrived sessions ending early, steps saved per session,
    and wrong showings per session before acceptance (or until arrival).
    """
    q = p[(p.group == 'search') & (p.sharing == 'unique') & (p.kind != 'null') & p.arrived & (p.observed >= 1)]
    rows = []
    for method, g in q.groupby('method'):
        g = g.dropna(subset=['score1'])
        if g.empty:
            continue
        for c in coverages:
            thr = g.score1.quantile(1 - c) if c < 1 else -np.inf
            early, saved, wrong = [], [], []
            for _, s in g.groupby(['seed', 'family', 'beta', 'session']):
                s = s.sort_values('observed')
                shown = s[s.score1 >= thr]
                accepted = shown[shown.hitk == 1]
                if len(accepted):
                    first = accepted.observed.iloc[0]
                    early.append(1.0)
                    saved.append(float(s.arrival.iloc[0] - first))
                    wrong.append(float(((shown.observed < first) & (shown.hitk == 0)).sum()))
                else:
                    early.append(0.0)
                    saved.append(0.0)
                    wrong.append(float((shown.hitk == 0).sum()))
            rows.append(dict(method=method, coverage=c, sessions=len(early), ended_early=np.mean(early),
                             steps_saved=np.mean(saved), wrong_shown=np.mean(wrong)))
    return pd.DataFrame(rows)


def _markdown(df: pd.DataFrame) -> str:
    cols = [df.index.name or ''] + [str(c) for c in df.columns]
    lines = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for idx, row in df.iterrows():
        cells = [str(idx)] + ['' if pd.isna(v) else (f'{v:.2f}' if isinstance(v, (float, np.floating)) else str(v))
                              for v in row]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def write_summary(output: Path, points: pd.DataFrame, methods: list[str]):
    table, lines = summarise(points, methods)
    table.to_csv(output / 'summary.csv', index=False)
    p = _prepare(points)
    sections = ['# TPC-DS destination benchmark', '',
                'Rule check (best trajectory vs best reference, unique sharing, 2+ steps before arrival):', '']
    sections += [f'- {l}' for l in lines] + ['']
    for sharing in sorted(table.sharing.unique()):
        sub = table[(table.sharing == sharing) & (table.group == 'search') & (table.slice == '2 before')]
        if not sub.empty:
            sections += [f'hit@{TOP_K}, search methods, {sharing}, 2 steps before arrival:', '',
                         _markdown(sub.pivot_table(index='method', columns='setting', values='hitk')), '']
        sub = table[(table.sharing == sharing) & (table.group == 'search') & (table.slice == '1 before')]
        if not sub.empty:
            sections += [f'hit@{TOP_K}, search methods, {sharing}, 1 step before arrival:', '',
                         _markdown(sub.pivot_table(index='method', columns='setting', values='hitk')), '']
        sub = table[(table.sharing == sharing) & (table.slice == '2 before')]
        if not sub.empty:
            sections += [f'panel P@{PANEL_K}, all methods, {sharing}, 2 steps before arrival:', '',
                         _markdown(sub.pivot_table(index='method', columns='setting', values='p10')), '']
    extra = {
        'by_fraction': (by_fraction(p[p.sharing == 'unique']),
                        f'hit@{TOP_K} by fraction of the trajectory observed (unique, arrived sessions):'),
        'by_directedness': (by_directedness(p[p.sharing == 'unique']),
                            f'hit@{TOP_K} by realised directedness (G1, unique, >= 2 steps out; REACT-IDA is 0.31):'),
        'risk_coverage': (risk_coverage(p), 'Selective hit@5 and null false-destination rate by coverage '
                                            '(unique, >= 2 steps before arrival):'),
        'candidate_classes': (candidate_classes(p), 'Candidate classes (unique, >= 2 steps before arrival):'),
    }
    for name, (df, title) in extra.items():
        if df is not None and len(df):
            df.to_csv(output / f'{name}.csv')
            sections += [title, '', _markdown(df.round(3)), '']
    el = elicitation(p)
    if len(el):
        el.to_csv(output / 'elicitation.csv', index=False)
        sections += ['Post-hoc elicitation without anchoring (unique, arrived sessions):', '',
                     _markdown(el.set_index('method').round(3)), '']
    sess = p[p.kind != 'null'].drop_duplicates(['seed', 'family', 'beta', 'sharing', 'session'])
    arr = sess.groupby(['family', 'beta'], dropna=False).agg(sessions=('arrived', 'size'), arrived=('arrived', 'mean'),
                                                             improving=('improving', 'mean')).reset_index()
    sections += ['Arrival rate and realised directedness by generator (per session, null sessions excluded):', '',
                 arr.round(3).to_string(index=False), '']
    null = p[(p.kind == 'null') & (p.group == 'search')]
    if not null.empty:
        spurious = null.groupby(['seed', 'family', 'beta', 'sharing', 'session', 'method']).hitk.mean() \
            .groupby('method').mean().round(3)
        sections += ['Null sessions (no target): share of prefixes where a top-5 candidate matches some plant:', '',
                     spurious.to_string(), '']
    (output / 'summary.md').write_text('\n'.join(sections) + '\n')
    print('\n'.join(sections))


# ---------------------------------------------------------------------- cli

def llm_sessions(seeds, settings, per_setting: int, n_plants: int) -> list[list]:
    """Seeded subsample of non-null unique sessions for the LLM methods."""
    out = []
    for fam, beta in settings:
        cands = [(s, fam, beta, 'unique', i) for s in seeds for i in range(n_plants)]
        cands.sort(key=lambda x: _code(('llm',) + x))
        out += [list(c) for c in cands[:per_setting]]
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--sf', type=float, default=1.0)
    ap.add_argument('--seeds', type=int, nargs='+', default=[0])
    ap.add_argument('--betas', type=float, nargs='+', default=BETAS)
    ap.add_argument('--families', nargs='+', default=['G1', 'G2'])
    ap.add_argument('--sharing', nargs='+', default=['unique', 'shared'])
    ap.add_argument('--per-kind', type=int, default=None, help='default: 6 (narrow) or 4 (Tier A)')
    ap.add_argument('--view', default='narrow', help="'narrow' or 'A' (Tier A)")
    ap.add_argument('--n-null', type=int, default=4)
    ap.add_argument('--max-steps', type=int, default=40)
    ap.add_argument('--p-back', type=float, default=0.1)
    ap.add_argument('--p-typo', type=float, default=0.05)
    ap.add_argument('--tau', type=float, default=10.0)
    ap.add_argument('--row-beta', type=float,
                    help='GR family (policies.row_overlap): inverse temperature of the softmax over the row-overlap gain')
    ap.add_argument('--row-gain', choices=['jaccard', 'log'], default=None,
                    help="GR family: the gain is the change in row Jaccard ('jaccard', the default) or in its log")
    ap.add_argument('--structural-gain', type=float, default=PlantConfig().structural_gain)
    ap.add_argument('--tail-fraction', type=float, default=PlantConfig().tail_fraction)
    ap.add_argument('--compositional-swap', type=float, default=PlantConfig().compositional_swap)
    ap.add_argument('--methods', nargs='+', default=None, choices=list(METHODS),
                    help='default: every non-LLM method; LLM methods are added when --llm-cmd is given')
    ap.add_argument('--models-dir', help='trained sequence models (python -m tpcds_destinations.sequence train)')
    ap.add_argument('--llm-cmd', help='e.g. "claude -p --model claude-haiku-5-5"; enables llm_log and llm_goal')
    ap.add_argument('--llm-settings', nargs='+', default=['G1:3.87', 'G2'],
                    help='generator settings whose sessions are subsampled for the LLM methods')
    ap.add_argument('--llm-per-setting', type=int, default=100)
    ap.add_argument('--rankers', nargs='*', default=RANKERS)
    ap.add_argument('--process-model', type=Path, help='GP family: model.json from query_data_predictor.process_model')
    ap.add_argument('--process-profile', help='GP family: the source whose strategy mix to use')
    ap.add_argument('--process-sessions', type=Path, help='GP family: sessions.csv and sim_sessions.csv directory')
    ap.add_argument('--process-depth', choices=['profile', 'full'], default='profile', help='GP family: target depth')
    ap.add_argument('--process-arm', choices=['whole', 'shallow-1', 'shallow-2', 'shallow'],
                    help='GP family: whole or shallow plants (shallow.py); shallow arms use shallow databases')
    ap.add_argument('--process-depths', type=Path, help='GP family: JSON depth distribution (process_sim.load_depths)')
    ap.add_argument('--process-depths-key', default='depths_all', help='GP family: key in --process-depths')
    ap.add_argument('--process-share', type=float,
                    help='GP v2: probability that a session pursues a target (instead of the v1 rule)')
    ap.add_argument('--process-n', type=int, help='GP v2: sessions per block (default: plants plus --n-null)')
    ap.add_argument('--process-max-steps', type=int, help='GP v2: step cap per session (default 60)')
    ap.add_argument('--process-infeasible', choices=['redraw', 'skip', 'end', 'feasible'],
                    help='GP v2: an action with no move (process_sim.ProcessAnalyst; default redraw, as v1)')
    ap.add_argument('--process-rationality', type=float,
                    help='GP: beta of directed move choice, p ~ exp(-beta * delta distance); 0 and inf allowed '
                         '(process_sim.ProcessAnalyst; default: follow the progress label, as GP v2)')
    from . import dials as dialmod
    dialmod.add_arguments(ap, prefix='--process-')
    ap.add_argument('--process-strategy', type=int, help='GP: every session uses this strategy (presets)')
    ap.add_argument('--process-fits', type=Path, nargs=2, metavar=('GEOMETRIC', 'SEMIMARKOV'),
                    help='GP v2: fit directories; the profile\'s model is chosen by process_sim.LENGTH_MODEL')
    ap.add_argument('--prereg', type=Path, help='the frozen pre-registration a GP v2 held-out run follows')
    ap.add_argument('--shallow-root', type=Path, default=Path('data/tpcds_shallow'))
    ap.add_argument('--ranker-families', nargs='*', default=['G2'],
                    help='generator families on which the (slow) v2 in-result rankers run')
    ap.add_argument('--max-sessions', type=int, help='sessions per block (debugging)')
    ap.add_argument('--workers', type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument('--shard', default='0/1', help='i/N: run only specs whose index is i mod N')
    ap.add_argument('--data-root', type=Path, default=Path('data/tpcds_dest'))
    ap.add_argument('--llm-only', action='store_true',
                    help='run only the LLM subsample sessions (use with --methods llm_log llm_goal)')
    ap.add_argument('--resummarize', action='store_true')
    ap.add_argument('--include', type=Path, nargs='*', default=[],
                    help='with --resummarize: other run directories whose points are added (e.g. an --llm-only run)')
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format='%(message)s')
    dialmod.apply_preset(args, prefix='process_')

    if args.resummarize:
        points = pd.concat([pd.read_csv(d / 'points.csv.gz', low_memory=False) for d in [args.output] + args.include],
                           ignore_index=True)
        methods = sorted(set(points.method))
        write_summary(args.output, points, methods)
        return 0
    if args.process_share is not None and any(s >= 100 for s in args.seeds) and not (args.prereg and args.prereg.exists()):
        print('GP v2 on held-out seeds (100+) needs --prereg FILE, the frozen pre-registration', file=sys.stderr)
        return 1
    if (args.output / 'points.csv.gz').exists():
        print(f'{args.output} already has results; output directories are never overwritten', file=sys.stderr)
        return 1
    if os.environ.get('PYTHONHASHSEED') != '0':
        logger.warning('PYTHONHASHSEED is not 0; MDI tie-breaking may not reproduce')
    methods = args.methods or (DEFAULT + (sorted(SPARSE) if args.llm_cmd else []))
    if any(m in NEEDS_MODELS for m in methods) and not args.models_dir:
        methods = [m for m in methods if m not in NEEDS_MODELS]
        logger.warning('no --models-dir: sequence models skipped')
    if any(m in SPARSE for m in methods) and not args.llm_cmd:
        ap.error('LLM methods need --llm-cmd')
    shard_i, shard_n = map(int, args.shard.split('/'))
    plant_config = PlantConfig.for_view(args.view, **({'per_kind': args.per_kind} if args.per_kind else {}),
                                        structural_gain=args.structural_gain, tail_fraction=args.tail_fraction,
                                        compositional_swap=args.compositional_swap)
    shallow = bool(args.process_arm and args.process_arm.startswith('shallow'))
    if shallow:  # GP on shallow databases (shallow.py)
        from .shallow import ShallowConfig, build_shallow
        plant_config = ShallowConfig()
    n_plants = plant_config.per_kind * len(plant_config.kinds)
    db_dirs = {}
    for seed in args.seeds:
        if shallow:
            d = build_shallow(args.sf, seed, plant_config, args.shallow_root)
        else:
            d = build(args.sf, seed, plant_config, args.data_root, view=args.view)
        db_dirs[str(seed)] = str(d)
        backend, _ = open_db(str(d))
        global_insights(backend)
        if ('insight_generic' in methods or 'goal_recog' in methods or 'goal_recog_matched' in methods
                or any(m.startswith('pool_overlap') for m in methods)):
            from .miners import generic_insights
            generic_insights(backend)
        if 'subgroup_beam' in methods:
            from .miners import subgroup_insights
            subgroup_insights(backend)
    gen = {'p_back': args.p_back, 'p_typo': args.p_typo, 'tau': args.tau, 'max_steps': args.max_steps}
    if 'GR' in args.families:
        if args.row_beta is None:
            ap.error('the GR family needs --row-beta')
        gen.update(row_beta=args.row_beta, row_gain=args.row_gain or 'jaccard')
    elif args.row_beta is not None or args.row_gain is not None:
        ap.error('--row-beta and --row-gain apply to the GR family only')
    if 'GP' in args.families:
        from .process_sim import gp_settings, profile_model
        model = args.process_model or profile_model(args.process_profile, *args.process_fits)
        gen.update(gp_settings(model, args.process_profile, args.process_sessions, args.process_depth,
                               args.process_arm, args.process_depths, args.process_share, args.process_n,
                               args.process_max_steps, args.process_depths_key, args.process_infeasible,
                               args.process_rationality, dialmod.settings_from_args(args, 'process_'),
                               args.process_strategy))
    settings = [(s, math.nan) if ':' not in s else ('G1', float(s.split(':')[1])) for s in args.llm_settings]
    llm_subsample = llm_sessions(args.seeds, settings, args.llm_per_setting, n_plants) if args.llm_cmd else []
    opts = dict(db_dirs=db_dirs, n_null=args.n_null, gen=gen, methods=methods, rankers=args.rankers,
                ranker_families=args.ranker_families, models_dir=args.models_dir, llm_cmd=args.llm_cmd,
                llm_cache=str(args.output / 'llm_cache'), llm_sessions=llm_subsample)
    def n_sessions(fam):
        return args.process_n if fam == 'GP' and args.process_n else n_plants + args.n_null
    specs = [(seed, fam, beta, sharing, i)
             for seed in args.seeds for fam, beta in gen_settings(args.betas, args.families)
             for sharing in args.sharing for i in range(min(n_sessions(fam), args.max_sessions or n_sessions(fam)))]
    if args.llm_only:
        specs = [tuple(s) for s in llm_subsample]
    specs = [s for k, s in enumerate(specs) if k % shard_n == shard_i]
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / 'sessions').mkdir(exist_ok=True)
    if 'GR' not in args.families:  # config.json of a sweep without GR is what it was before GR existed
        del args.row_beta, args.row_gain
    config = dict(vars(args), output=str(args.output), data_root=str(args.data_root), db_dirs=db_dirs,
                  plant_config=asdict(plant_config), gen=gen, betas=[repr(b) for b in args.betas], methods=methods,
                  llm_sessions=llm_subsample)
    (args.output / 'config.json').write_text(json.dumps(config, indent=1, default=str))

    def path(spec):
        seed, fam, beta, sharing, i = spec
        return args.output / 'sessions' / f's{seed}_{fam}_b{beta}_{sharing}_{i:02d}.json'

    todo = [s for s in specs if not path(s).exists()]
    logger.info('%d specs, %d to run, %d workers, methods: %s', len(specs), len(todo), args.workers, methods)
    t0 = time.time()
    done = 0
    # Spawned workers: a forked DuckDB connection is not safe to use in the child.
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context('spawn')) as pool:
        futures = {pool.submit(run_session, s, opts): s for s in todo}
        for fut in as_completed(futures):
            spec = futures[fut]
            recs = fut.result()
            tmp = path(spec).with_suffix('.tmp')
            tmp.write_text(json.dumps(recs, default=float))
            os.replace(tmp, path(spec))
            done += 1
            if done % 50 == 0 or done == len(todo):
                logger.info('%d/%d sessions, %.0f s', done, len(todo), time.time() - t0)
    records = [r for s in specs for r in json.loads(path(s).read_text())]
    points = pd.DataFrame(records)
    with gzip.open(args.output / 'points.csv.gz', 'wt') as f:
        points.to_csv(f, index=False)
    write_summary(args.output, points, methods)
    return 0


if __name__ == '__main__':
    sys.exit(main())
