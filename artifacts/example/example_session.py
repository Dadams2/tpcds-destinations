"""Running example: one real generated session of the literature base analyst, step by step.

The session is not hand-made. It is session SESSION of the block that `run.py` simulates for dev seed
SEED with

    --families GP --sharing unique --process-preset literature-base --process-arm shallow-2
    --process-share 0.5 --process-n 60 --process-infeasible feasible --process-rationality 3.87

(every dial off), rebuilt here with the generator's own classes and the seed parts of
`process_sim.gp_block`. A recording subclass of `ProcessAnalyst` notes, at every step, the action
the model drew, the concrete moves of that kind, and each move's change in distance to the goal; it
draws nothing itself, and the script checks that its session equals the one `gp_block` returns.

    PYTHONPATH=src:<query-data-predictor>/src PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
        .venv/bin/python artifacts/example/example_session.py            # the example (seed 0-9 only)
    ... example_session.py --scan                                        # list the sessions that qualify

Writes example.json and example.md next to this file. If they exist, the script rebuilds the example
and reports whether it equals the files (it never overwrites them).
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import sys

import duckdb
import numpy as np
from scipy.stats import binom

from query_data_predictor.process_model import ACTIONS, ProcessModel
from tpcds_destinations import dials as dialmod
from tpcds_destinations.backend import open_db
from tpcds_destinations.policies import Env
from tpcds_destinations.process_sim import ProcessAnalyst, first_state, gp_block, gp_settings, start_and_target
from tpcds_destinations.schema import BY_NAME, atom_sql, where_sql
from tpcds_destinations.shallow import ShallowConfig, build_shallow
from tpcds_destinations.trajectories import ARRIVAL, Simulator, block_targets

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
VIEW = 'facts'  # the name the code gives the denormalised fact view (backend.Backend.sql, process_sim.TABLE)
SEED, SESSION = 2, 18  # the example, picked by hand from the --scan list (CHOICE)
CHOICE = ('Picked by hand among the 11 sessions of dev seeds 0-3 that are directed, arrive in 5-7 steps and '
          'contain a non-progress step (`--scan --seeds 0 1 2 3` lists them), for a categorical pattern and a mix '
          'of step kinds. No criterion was relaxed.')
ARM, SHARING, N_SESSIONS, BETA = 'shallow-2', 'unique', 60, 3.87
NON_PROGRESS = ('group', 'browse', 'view', 'backtrack', 'switch')

LABELS = {
    'i_category': 'item category', 'i_class': 'item class', 'i_size': 'item size', 'i_color': 'item colour',
    'd_year': 'year of sale', 'd_moy': 'month of sale', 'd_qoy': 'quarter of sale', 'd_day_name': 'weekday of sale',
    's_store_name': 'store', 'c_preferred_cust_flag': 'preferred-customer flag',
    'c_birth_month': "customer's birth month", 'ca_state': "customer's state",
    'ca_location_type': 'address type', 'ca_gmt_offset': "customer's GMT offset", 'cd_gender': 'gender',
    'cd_marital_status': 'marital status', 'cd_education_status': 'education', 'cd_credit_rating': 'credit rating',
    'cd_dep_count': 'dependants', 'hd_buy_potential': 'household buy potential',
    'hd_vehicle_count': 'household vehicles', 'hd_dep_count': 'household dependants',
    'ib_lower_bound': 'income band (lower bound)', 'ss_quantity': 'quantity', 'ss_sales_price': 'sales price',
    'ss_net_profit': 'net profit', 'ss_ext_discount_amt': 'discount amount',
}
GLOSS = {  # TPC-DS codes
    'cd_marital_status': {'M': 'married', 'S': 'single', 'D': 'divorced', 'W': 'widowed', 'U': 'unknown'},
    'cd_gender': {'M': 'male', 'F': 'female'},
    'c_preferred_cust_flag': {'Y': 'yes', 'N': 'no'},
}
OPS = {'eq': '=', 'ge': '>=', 'lt': '<'}


def atom_text(a) -> str:
    """A predicate in words: 'marital status = D (divorced)', 'net profit >= 1100'."""
    if BY_NAME[a.field].numeric:
        return f'{LABELS[a.field]} {OPS[a.op]} {float(a.term):g}'
    gloss = GLOSS.get(a.field, {}).get(a.term)
    return f'{LABELS[a.field]} = {a.term}' + (f' ({gloss})' if gloss else '')


def atom_json(a) -> dict:
    return dict(field=a.field, op=a.op, term=a.term, sql=atom_sql(a), text=atom_text(a))


def state_text(state: dict, grouping=None) -> str:
    s = ' AND '.join(atom_text(a) for a in state.values()) or '(no filter)'
    return s + (f'; grouped by {LABELS[grouping]}' if grouping else '')


def move_text(kind: str, old: dict, new: dict, grouping) -> str:
    """What a concrete move does to the state, in words."""
    if kind in ('group', 'browse'):
        return f'group by {LABELS[grouping]}'
    if kind in ('view', 'collect'):
        return 'look at the same display again'
    if kind in ('backtrack', 'switch'):
        return f'go back to: {state_text(new, grouping)}'
    added = [a for f, a in new.items() if f not in old]
    changed = [(old[f], a) for f, a in new.items() if f in old and old[f] != a]
    dropped = [a for f, a in old.items() if f not in new]
    parts = [f'add {atom_text(a)}' for a in added]
    parts += [f'change {atom_text(o)} to {atom_text(a)}' for o, a in changed]
    parts += [f'drop {atom_text(a)}' for a in dropped]
    return '; '.join(parts) or 'no change'


class Recorder(ProcessAnalyst):
    """ProcessAnalyst that writes down what `run` does. It adds no random draw."""

    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self.trace: list[dict] = []
        self._calls: list[tuple[str, int]] = []
        self._drawn: list[tuple[int, str]] = []
        self.length = None
        step, draw_length = self.m.step, self.m.draw_length

        def rec_step(dataset, state, prev_size, prev, rng):
            z, a = step(dataset, state, prev_size, prev, rng)
            self._drawn.append((int(z), ACTIONS[a]))
            return z, a

        def rec_length(dataset, state, rng):
            self.length = draw_length(dataset, state, rng)
            return self.length
        self.m.step, self.m.draw_length = rec_step, rec_length

    def _moves(self, kind, state, grouping, history, target, rng, displays=None):
        out = super()._moves(kind, state, grouping, history, target, rng, displays)
        self._calls.append((kind, len(out)))
        return out

    def _choose(self, moves, label, state, grouping, target, rng):
        chosen = super()._choose(moves, label, state, grouping, target, rng)
        d0 = self.sim._distance(state, grouping, target) if target else None
        delta = np.array([self.sim._distance(s, g, target) - d0 for s, g, _ in moves]) if target else None
        if delta is not None and not math.isinf(self.rationality):
            w = np.exp(-self.rationality * (delta - delta.min()))
            p = w / w.sum()
        else:
            p = None
        z, drawn = self._drawn[-1]
        self.trace.append(dict(mode=z, drawn=drawn, tried=list(self._calls), kind=self._calls[-1][0],
                               moves=list(moves), index=next(i for i, m in enumerate(moves) if m is chosen),
                               before=(dict(state), grouping), d0=d0, delta=delta, p=p, label=label))
        self._calls = []
        return chosen


def process_settings() -> dict:
    """The generator settings run.py records for this cell (`gen.process_*` in its config.json)."""
    preset = dialmod.load_preset('literature-base')
    assert preset['rationality'] == BETA and preset['infeasible'] == 'feasible' and preset['share'] == 0.5
    return gp_settings(Path(preset['model']), preset['profile'], None, 'profile', ARM, None, preset['share'],
                       N_SESSIONS, preset['max_steps'], 'depths_all', preset['infeasible'], preset['rationality'],
                       None, None)


def block(seed: int, record: bool):
    """The block's sessions, as `gp_block` builds them; with `record`, through a Recorder (returns
    (sessions, traces, lengths, strategies, analyst, backend, scorer, sim))."""
    db = build_shallow(1.0, seed, ShallowConfig(), ROOT / 'data/tpcds_shallow')
    backend, scorer = open_db(str(db))
    process = process_settings()
    if not record:
        return gp_block(backend, scorer, seed, SHARING, 4, process), backend, scorer, db
    spec = json.loads(Path(process['process_model']).read_text())
    model = ProcessModel.from_json(spec)
    profile = spec['datasets'].index(process['process_profile'])
    sim = Simulator(backend.atoms, scorer.jaccard, seed, env=Env(backend))
    analyst = Recorder(model, profile, sim, backend, process['process_max_steps'], process['process_infeasible'],
                       process['process_rationality'], process.get('process_dials'), scorer.plants)
    plants = block_targets(scorer.plants, SHARING, 0, [seed, sum(map(ord, SHARING)), 1])
    rng = np.random.default_rng([seed, sum(map(ord, SHARING)), 29])
    out, next_plant = [], 0
    for i in range(process['process_n']):
        z = first_state(analyst, rng, None)
        directed = rng.random() < process['process_shares'][analyst.strategy(z)]
        start, plant = start_and_target(plants, next_plant, rng, ARM, process['process_depths'], directed)
        next_plant += directed
        analyst.trace, analyst._calls, analyst._drawn, analyst.length = [], [], [], None
        sess = analyst.run(f'{i:02d}', plant, z, [seed, 31, sum(map(ord, SHARING)), i], start)
        out.append(dict(session=sess, trace=analyst.trace, length=analyst.length, z=z,
                        strategy=spec['strategy_names'][analyst.strategy(z)], start=start))
    return out, analyst, backend, scorer, sim, db, spec


def qualifies(sess, lo: int, hi: int) -> bool:
    kinds = [s.kind for s in sess.steps[1:]]
    return (sess.plant is not None and sess.arrival is not None and lo <= sess.arrival <= hi
            and any(k in NON_PROGRESS for k in kinds))


def scan(seeds, lo, hi) -> int:
    print(f'directed {ARM} sessions that arrive in {lo}-{hi} steps with a non-progress step:')
    for seed in seeds:
        sessions, _, _, _ = block(seed, record=False)
        for i, s in enumerate(sessions):
            if qualifies(s, lo, hi):
                print(f'  seed {seed} session {i:02d}  plant {s.plant.plant_id} ({s.plant.kind}): '
                      f'{state_text({a.field: a for a in s.plant.atoms})}  | steps: '
                      + ' '.join(st.kind for st in s.steps[1:]))
    return 0


def plant_record(plant, backend, scorer, db: Path, con) -> dict:
    """The plant as the manifest records it, the scorer's significance test, and SQL with its results."""
    manifest = json.loads((db / 'manifest.json').read_text())
    final_rank = manifest['final_oracle_ranks'][[p['plant_id'] for p in manifest['plants']].index(plant.plant_id)]
    ctx, pat, n = where_sql(plant.context), where_sql(plant.pattern), backend.n
    k, n_c = backend.count(tuple(plant.atoms)), backend.count(tuple(plant.context))
    n_p = backend.count(tuple(plant.pattern))
    p0 = n_p / n
    dest_sql = f'SELECT * FROM {VIEW} WHERE {where_sql(plant.atoms)}'
    count_sql = f'SELECT COUNT(*) FROM {VIEW} WHERE {where_sql(plant.atoms)}'
    see_sql = (f"SELECT 'inside the context' AS scope, COUNT(*) AS n_rows,\n"
               f"       SUM(CASE WHEN {pat} THEN 1 ELSE 0 END) AS pattern_rows,\n"
               f"       AVG(CASE WHEN {pat} THEN 1.0 ELSE 0.0 END) AS pattern_share\n"
               f"FROM {VIEW} WHERE {ctx}\n"
               f"UNION ALL\n"
               f"SELECT 'all rows', COUNT(*), SUM(CASE WHEN {pat} THEN 1 ELSE 0 END),\n"
               f"       AVG(CASE WHEN {pat} THEN 1.0 ELSE 0.0 END)\n"
               f"FROM {VIEW}\nORDER BY scope DESC")
    dest_rows = con.execute(count_sql).fetchone()[0]
    see = [dict(scope=r[0], n_rows=int(r[1]), pattern_rows=int(r[2]), pattern_share=float(r[3]))
           for r in con.execute(see_sql).fetchall()]
    inside, overall = see[0], see[1]
    assert inside['scope'] == 'inside the context'
    # the SQL on the Parquet file must agree with the generator's bitmap backend and the manifest
    assert dest_rows == k == plant.extension_rows, (dest_rows, k, plant.extension_rows)
    assert (inside['n_rows'], inside['pattern_rows']) == (n_c, k) and n_c == plant.context_rows
    assert (overall['n_rows'], overall['pattern_rows']) == (n, n_p)
    assert math.isclose(inside['pattern_share'], plant.context_rate) and math.isclose(overall['pattern_share'], p0)
    out = dict(
        plant_id=plant.plant_id, kind=plant.kind,
        context=[atom_json(a) for a in plant.context], pattern=[atom_json(a) for a in plant.pattern],
        text=state_text({a.field: a for a in plant.atoms}),
        context_rows=plant.context_rows, extension_rows=plant.extension_rows, table_rows=n,
        baseline_rate=plant.baseline_rate, context_rate=plant.context_rate,
        lift=plant.context_rate / plant.baseline_rate,
        oracle_rank=plant.oracle_rank, final_oracle_rank=final_rank,
        # Scorer.valid: the pattern predicate over-represented within the context (lift >= 1.5, p < 1e-3)
        scorer_lift=(k / n_c) / p0, scorer_binomial_p=float(binom.sf(k - 1, n_c, p0)),
        scorer_valid=bool(scorer.valid(plant.atoms)),
        sql=dict(view=VIEW, destination=dest_sql, destination_count=count_sql, destination_rows=int(dest_rows),
                 see_pattern=see_sql, see_pattern_result=see))
    if not BY_NAME[plant.pattern[0].field].numeric:
        f = plant.pattern[0].field
        by_sql = (f"SELECT {f}, COUNT(*) AS n_rows,\n"
                  f"       COUNT(*) * 1.0 / SUM(COUNT(*)) OVER () AS share_in_context,\n"
                  f"       (SELECT COUNT(*) FROM {VIEW} g WHERE g.{f} IS NOT DISTINCT FROM f.{f}) * 1.0\n"
                  f"         / (SELECT COUNT(*) FROM {VIEW}) AS share_overall\n"
                  f"FROM {VIEW} f WHERE {ctx}\nGROUP BY {f} ORDER BY n_rows DESC")
        rows = con.execute(by_sql).fetchall()
        out['sql'].update(group_by=by_sql, group_by_result=[
            dict(value='NULL' if r[0] is None else r[0], n_rows=int(r[1]), share_in_context=float(r[2]),
                 share_overall=float(r[3])) for r in rows])
        top = out['sql']['group_by_result'][0]
        assert (top['value'], top['n_rows']) == (plant.pattern[0].term, k)
    return out


def build_example(seed: int, index: int) -> dict:
    sessions, analyst, backend, scorer, sim, db, spec = block(seed, record=True)
    reference, _, _, _ = block(seed, record=False)
    same = all(a['session'].steps == b.steps and a['session'].arrival == b.arrival
               and (a['session'].plant.plant_id if a['session'].plant else None)
               == (b.plant.plant_id if b.plant else None) for a, b in zip(sessions, reference))
    assert same and len(sessions) == len(reference), 'the recorded block differs from gp_block'
    rec = sessions[index]
    sess, trace, plant = rec['session'], rec['trace'], rec['session'].plant
    assert plant is not None, 'the example session must be directed'
    assert len(trace) == len(sess.steps) - 1
    target = {a.field: a for a in plant.atoms}
    con = duckdb.connect()
    con.execute(f"CREATE VIEW {VIEW} AS SELECT * FROM read_parquet('{db / 'facts.parquet'}')")

    def observed(state: dict, grouping, t: int) -> dict:
        atoms = tuple(state.values())
        rows = backend.count(atoms)
        sql = f'SELECT COUNT(*) FROM {VIEW} WHERE {where_sql(atoms)}'
        assert con.execute(sql).fetchone()[0] == rows
        d_arrival = sim._distance(state, None, target)
        jac = float(scorer.jaccard([atoms], tuple(plant.atoms))[0])
        return dict(state=[atom_json(a) for a in atoms], grouping=grouping, state_text=state_text(state, grouping),
                    where=where_sql(atoms), rows=int(rows), distance=sim._distance(state, grouping, target),
                    distance_ignoring_grouping=d_arrival, jaccard=jac,
                    arrival_checked=bool(d_arrival <= 1), arrived=bool(sess.arrival == t))

    start = {a.field: a for a in rec['start']}
    steps = [dict(step=0, kind='start', **observed(start, None, 0))]
    for t, tr in enumerate(trace, start=1):
        st = sess.steps[t]
        old, old_g = tr['before']
        moves, delta, p = tr['moves'], tr['delta'], tr['p']
        # distinct outcomes: several concrete moves can lead to the same display (jump)
        groups: dict = {}
        for i, (s, g, _) in enumerate(moves):
            groups.setdefault((frozenset(s.items()), g), []).append(i)
        def outcome(i):
            s, g, _ = moves[i]
            ids = groups[(frozenset(s.items()), g)]
            return dict(move=move_text(tr['kind'], old, s, g), delta=float(delta[i]),
                        probability=float(p[ids].sum()), distance_after=float(tr['d0'] + delta[i]))
        chosen = outcome(tr['index'])
        key = lambda i: (frozenset(moves[i][0].items()), moves[i][1])  # noqa: E731
        firsts = [ids[0] for k, ids in groups.items() if k != key(tr['index'])]
        alts = []
        for d in sorted(set(float(delta[i]) for i in firsts)):  # the first other move at each delta, best first
            alts.append(outcome(next(i for i in firsts if float(delta[i]) == d)))
        classes = Counter(float(delta[ids[0]]) for ids in groups.values())
        mass = {d: float(sum(p[ids].sum() for ids in groups.values() if float(delta[ids[0]]) == d)) for d in classes}
        new = {a.field: a for a in st.filters}
        grouping = st.grouping[0] if st.grouping else None
        assert moves[tr['index']][0] == new and moves[tr['index']][1] == grouping and st.kind == tr['kind']
        steps.append(dict(
            step=t, strategy=rec['strategy'], mode=tr['mode'], drawn_kind=tr['drawn'],
            infeasible_kinds=[k for k, n in tr['tried'] if n == 0], kind=tr['kind'], coarse_action=st.action_type,
            n_moves=len(groups), distance_before=float(tr['d0']), chosen=chosen, alternatives=alts[:3],
            moves_by_delta=[dict(delta=d, moves=classes[d], probability=mass[d]) for d in sorted(classes)],
            progress='closer' if chosen['delta'] < 0 else ('same' if chosen['delta'] == 0 else 'farther'),
            **observed(new, grouping, t)))
    kinds = [s['kind'] for s in steps[1:]]
    return dict(
        command=('PYTHONPATH=src:../query-data-predictor/src '
                 'PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl '
                 f'.venv/bin/python artifacts/example/example_session.py --seed {seed} --session {index}'),
        seed=seed, session=index, session_id=sess.session_id, choice=CHOICE,
        run_session_file=f's{seed}_GP_bnan_{SHARING}_{index:02d}.json',
        seed_parts=dict(block_targets=[seed, sum(map(ord, SHARING)), 1], block_rng=[seed, sum(map(ord, SHARING)), 29],
                        session=[seed, 31, sum(map(ord, SHARING)), index]),
        database=str(db.relative_to(ROOT)), facts_sha256=json.loads((db / 'manifest.json').read_text())['facts_sha256'],
        settings=dict(preset='literature-base', arm=ARM, sharing=SHARING, sessions_per_block=N_SESSIONS, beta=BETA,
                      directed_share=0.5, infeasible='feasible', max_steps=60, dials='off',
                      model=str(Path(process_settings()['process_model']).relative_to(ROOT))),
        matches_gp_block=bool(same),
        strategy=rec['strategy'], drawn_length=rec['length'],
        action_mix={ACTIONS[i]: round(float(q), 4) for i, q in enumerate(analyst.m.act[analyst.m.emode[rec['z']], 0, 0])
                    if q > 0},
        arrival_rule=f'distance (ignoring grouping) <= 1 and row Jaccard with the destination >= {ARRIVAL}',
        arrival=sess.arrival, n_steps=len(sess.steps) - 1,
        non_progress_steps=[s['step'] for s in steps[1:] if s['kind'] in NON_PROGRESS],
        farther_steps=[s['step'] for s in steps[1:] if s['chosen']['delta'] > 0],
        kinds=kinds, plant=plant_record(plant, backend, scorer, db, con), steps=steps)


def fmt_p(p: float) -> str:
    return f'{p:.3f}' if p >= 0.001 else f'{p:.1e}'


def markdown(ex: dict) -> str:
    pl, sql = ex['plant'], ex['plant']['sql']
    inside, overall = sql['see_pattern_result']
    L = ['# Running example: one generated session', '',
         f"Session `{ex['session_id']}` of dev seed {ex['seed']} (file `{ex['run_session_file']}` in a `run.py` cell): "
         f"literature base model, beta = {BETA}, arm {ARM} (the analyst starts with no filter and the destination "
         f"is two predicates away), directed, every dial off. It is a real session of the generator, rebuilt "
         f"with the generator's classes and seed parts; the script checks that it equals the session "
         f"`process_sim.gp_block` returns (`matches_gp_block: {str(ex['matches_gp_block']).lower()}`).", '',
         CHOICE, '',
         'Regenerate (from the `tpcds-destinations` checkout; the script compares with the files here and '
         'never overwrites them):', '', '```sh', ex['command'], '```', '',
         f"Database: `{ex['database']}` (`facts.parquet` sha256 `{ex['facts_sha256'][:16]}...`), "
         f"{pl['table_rows']:,} rows. The denormalised view is called `{VIEW}` in the code.", '',
         '## The destination (plant)', '',
         f"Plant `{pl['plant_id']}`, kind `{pl['kind']}`.", '',
         '| | predicate | in words |', '|---|---|---|']
    L += [f"| context | `{a['sql']}` | {a['text']} |" for a in pl['context']]
    L += [f"| pattern | `{a['sql']}` | {a['text']} |" for a in pl['pattern']]
    L += ['',
          f"- Context rows: {pl['context_rows']:,}; destination rows (context AND pattern): {pl['extension_rows']:,}.",
          f"- Pattern rate inside the context {pl['context_rate']:.4f}, overall {pl['baseline_rate']:.4f}: "
          f"lift {pl['lift']:.2f} (manifest `context_rate` / `baseline_rate`).",
          f"- Planter's oracle rank of the pattern in its context: {pl['oracle_rank']} when planted, "
          f"{pl['final_oracle_rank']} on the final data.",
          f"- Scorer's significance test (`Scorer.valid`: lift >= 1.5 and one-sided binomial p < 1e-3): lift "
          f"{pl['scorer_lift']:.2f}, "
          + (f"p = {pl['scorer_binomial_p']:.3g}" if pl['scorer_binomial_p'] > 0 else 'p below 1e-300 (0 in floating point)')
          + f", valid = {str(pl['scorer_valid']).lower()}.",
          '', 'The destination:', '', '```sql', sql['destination'], '```', '',
          f"`{sql['destination_count']}` returns **{sql['destination_rows']:,}**.", '',
          'What an analyst would run to see the pattern:', '', '```sql', sql['see_pattern'], '```', '',
          '| scope | rows | pattern rows | pattern share |', '|---|---|---|---|']
    L += [f"| {r['scope']} | {r['n_rows']:,} | {r['pattern_rows']:,} | {r['pattern_share']:.4f} |"
          for r in (inside, overall)]
    L += ['', f"The pattern value holds {inside['pattern_share']:.1%} of the context's rows and "
              f"{overall['pattern_share']:.1%} of all rows."]
    if 'group_by' in sql:
        L += ['', 'The same thing as a breakdown of the context:', '', '```sql', sql['group_by'], '```', '',
              f"| {pl['pattern'][0]['field']} | rows | share in context | share overall |", '|---|---|---|---|']
        L += [f"| {r['value']} | {r['n_rows']:,} | {r['share_in_context']:.4f} | {r['share_overall']:.4f} |"
              for r in sql['group_by_result']]
    L += ['', '## The session', '',
          f"The analyst is a{'n' if ex['strategy'][0] in 'aeiou' else ''} **{ex['strategy']}** (the model has one "
          f"mode per strategy). Its action mix: "
          + ', '.join(f'{k} {v:.3f}' for k, v in sorted(ex['action_mix'].items(), key=lambda kv: -kv[1])) + '. '
          f"The drawn session length was {ex['drawn_length']} steps counting the start; the session ended earlier, "
          f"on arrival at step {ex['arrival']}.", '',
          'At each step the model draws an action kind. If no concrete move of that kind exists in the current '
          'state, the kind is drawn again among the others. Among the concrete moves of the kind, the analyst '
          f'takes move m with probability proportional to exp(-{BETA} x delta(m)), where delta is the change in '
          'distance to the destination. Distance counts the destination\'s predicates that are missing (half '
          'if the display is grouped by that attribute) plus the predicates that do not belong to it.', '',
          '| step | kind | moves | chosen move | delta | p | state after | rows | distance | Jaccard | arrived |',
          '|---|---|---|---|---|---|---|---|---|---|---|',
          f"| 0 | start | | | | | {ex['steps'][0]['state_text']} | {ex['steps'][0]['rows']:,} | "
          f"{ex['steps'][0]['distance']:g} | {ex['steps'][0]['jaccard']:.3f} | |"]
    for s in ex['steps'][1:]:
        kind = s['kind'] if not s['infeasible_kinds'] else \
            f"{s['kind']} (drawn {', '.join(s['infeasible_kinds'])}: no such move)"
        L.append(f"| {s['step']} | {kind} | {s['n_moves']} | {s['chosen']['move']} | {s['chosen']['delta']:+g} | "
                 f"{fmt_p(s['chosen']['probability'])} | {s['state_text']} | {s['rows']:,} | {s['distance']:g} | "
                 f"{s['jaccard']:.3f} | {'yes' if s['arrived'] else ''} |")
    L += ['', f"Arrival: {ex['arrival_rule']}. It fires at step {ex['arrival']} "
              f"(Jaccard {ex['steps'][ex['arrival']]['jaccard']:.3f}). Looks and backtracks (group, view, "
              f"backtrack): "
              f"{', '.join(str(t) + ' (' + ex['steps'][t]['kind'] + ')' for t in ex['non_progress_steps'])}. "
              f"Steps that moved away from the destination: "
              + (', '.join(f"{t} ({ex['steps'][t]['kind']}, {ex['steps'][t]['chosen']['delta']:+g})"
                           for t in ex['farther_steps']) or 'none') + '.', '',
          '## The choice at each step', '',
          '`moves` are the distinct concrete moves of the drawn kind; the alternatives are the first other move '
          'at each delta, best first (at most three).', '']
    for s in ex['steps'][1:]:
        L += [f"**Step {s['step']}: {s['kind']}**" + (f" (the model drew {', '.join(s['infeasible_kinds'])} first; "
              f"no such move exists here)" if s['infeasible_kinds'] else '')
              + f", {s['n_moves']} move{'s' if s['n_moves'] != 1 else ''}, distance before {s['distance_before']:g}.",
              '', '| | move | delta | p |', '|---|---|---|---|',
              f"| chosen | {s['chosen']['move']} | {s['chosen']['delta']:+g} | {fmt_p(s['chosen']['probability'])} |"]
        L += [f"| alternative | {a['move']} | {a['delta']:+g} | {fmt_p(a['probability'])} |" for a in s['alternatives']]
        L += ['', 'All moves of this kind by delta: '
              + '; '.join(f"delta {c['delta']:+g}: {c['moves']} move{'s' if c['moves'] != 1 else ''}, total p "
                          f"{fmt_p(c['probability'])}" for c in s['moves_by_delta']) + '.', '']
    return '\n'.join(L) + '\n'


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--seed', type=int, default=SEED)
    ap.add_argument('--session', type=int, default=SESSION)
    ap.add_argument('--scan', action='store_true', help='list the qualifying sessions of --seeds and exit')
    ap.add_argument('--seeds', type=int, nargs='+', default=list(range(10)))
    ap.add_argument('--steps', type=int, nargs=2, default=[5, 7], help='arrival step range for --scan')
    ap.add_argument('--output', type=Path, default=HERE)
    args = ap.parse_args(argv)
    if any(not 0 <= s <= 9 for s in [args.seed] + (args.seeds if args.scan else [])):
        print('dev seeds 0-9 only', file=sys.stderr)
        return 1
    if args.scan:
        return scan(args.seeds, *args.steps)
    ex = build_example(args.seed, args.session)
    js, md = json.dumps(ex, indent=1) + '\n', markdown(ex)
    print(md)
    print(f"command: {ex['command']}\nseed: {ex['seed']}  session id: {ex['session_id']} "
          f"(index {ex['session']}; {ex['run_session_file']})")
    jp, mp = args.output / 'example.json', args.output / 'example.md'
    if jp.exists() or mp.exists():
        ok = jp.exists() and mp.exists() and jp.read_text() == js and mp.read_text() == md
        print(f"{jp} and {mp} exist and are {'identical to' if ok else 'DIFFERENT from'} this run; not overwritten")
        return 0 if ok else 1
    args.output.mkdir(parents=True, exist_ok=True)
    jp.write_text(js)
    mp.write_text(md)
    print(f'wrote {jp} and {mp}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
