"""LLM baselines, run on a subsample of sessions and prefixes (they call an external model).

- `llm_log`: the model sees the schema (attributes, tables, join depth, common
  values, numeric thresholds) and the analyst's actions with the size of each
  display, and proposes up to 5 destinations as JSON with a confidence each.
- `llm_goal` (a ceiling, not a baseline): the model is told a stated goal that
  names the destination's context and kind but not its pattern, as an analyst
  might phrase it, plus the 15 most over-represented values in that context. It
  measures what asking the analyst would buy.

Replies are cached on disk by prompt hash, so reruns are free and repeatable.
The command defaults to `claude -p --model claude-haiku-5-5` and is set with
the runner's --llm-cmd.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import shlex
import subprocess

from query_data_predictor.react_ida_gonogo import Atom
from .methods import Context, Scored, _clean, _dedupe
from .schema import BY_NAME

DEFAULT_CMD = 'claude -p --model claude-haiku-5-5'
OPS = ('eq', 'ne', 'ge', 'lt')


class Caller:
    def __init__(self, command: str, cache_dir: Path):
        self.command = shlex.split(command)
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.calls = 0

    def __call__(self, prompt: str) -> str:
        key = hashlib.sha256((' '.join(self.command) + '\n' + prompt).encode()).hexdigest()
        path = self.cache_dir / f'{key}.json'
        if path.exists():
            return json.loads(path.read_text())['reply']
        res = subprocess.run(self.command, input=prompt, capture_output=True, text=True, timeout=300)
        self.calls += 1
        path.with_suffix('.tmp').write_text(json.dumps({'prompt': prompt, 'reply': res.stdout,
                                                        'returncode': res.returncode}))
        path.with_suffix('.tmp').replace(path)
        return res.stdout


def parse(reply: str, valid_fields: set[str]) -> list[Scored]:
    m = re.search(r'\[.*\]', reply, re.S)
    if not m:
        return []
    try:
        data = json.loads(m.group(0))
    except json.JSONDecodeError:
        return []
    out = []
    for item in data if isinstance(data, list) else []:
        if not isinstance(item, dict):
            continue
        preds = item.get('filters', [])
        conf = item.get('confidence', 0.5)
        atoms = []
        for f in preds if isinstance(preds, list) else []:
            if isinstance(f, dict) and f.get('field') in valid_fields and f.get('op') in OPS and 'term' in f:
                term = f['term']
                if not BY_NAME[f['field']].numeric and f['op'] not in ('eq', 'ne'):
                    continue  # order comparisons on text attributes are not supported
                if BY_NAME[f['field']].numeric:
                    try:
                        term = repr(float(term))
                    except (TypeError, ValueError):
                        continue
                atoms.append(Atom(f['field'], f['op'], str(term)))
        if atoms and len({a.field for a in atoms}) == len(atoms):
            try:
                out.append((tuple(atoms), float(conf)))
            except (TypeError, ValueError):
                out.append((tuple(atoms), 0.5))
    return out


def schema_text(backend) -> str:
    lines = []
    for c in backend.cat:
        vals = backend.vocab.values[c]
        shown = vals if len(vals) <= 12 else vals[:12] + [f'... ({len(vals)} values)']
        a = BY_NAME[c]
        lines.append(f'- {c} (table {a.table}, join depth {a.depth}): {shown}')
    for c in backend.num:
        lines.append(f'- {c} (numeric, table {BY_NAME[c].table}): thresholds {backend.vocab.thresholds[c]}')
    return '\n'.join(lines)


FORMAT = ('Reply with JSON only: a list of up to 5 objects, most likely first, each '
          '{"filters": [{"field": ..., "op": "eq"|"ne"|"ge"|"lt", "term": ...}], "confidence": 0..1}. '
          'Use only the listed fields; categorical terms must be listed values; numeric terms should be listed thresholds.')


def log_prompt(ctx: Context) -> str:
    b = ctx.backend
    lines = []
    for i, s in enumerate(ctx.history[1:], 1):
        filt = ' AND '.join(f'{a.field} {a.op} {a.term}' for a in s.filters) or 'none'
        rows = 0 if s.typo else b.count(_clean(s.filters))
        what = f'{s.action_type} {s.field or ""}'.strip()
        grp = f', grouped by {s.grouping[0]}' if s.grouping else ''
        lines.append(f'{i}. {what} -> filters [{filt}]{grp}, {rows} rows')
    return ('An analyst is exploring a retail sales fact table (TPC-DS store_sales joined to its dimensions), '
            f'{b.n} rows. Somewhere in this data is a subset they are working toward: a combination of '
            'filters under which some value or measure is unusual.\n\nAttributes:\n' + schema_text(b) +
            '\n\nTheir actions so far, each with the display it produced:\n' + ('\n'.join(lines) or '(none yet)') +
            '\n\nPredict the subsets (as conjunctions of filters) the analyst is heading toward. ' + FORMAT)


GOAL_TEXT = {
    'structural': 'which customer or household characteristic is unusually common there',
    'join_only': "whether the customers' household income band is unusual there",
    'distributional': 'whether some of these sales have unusually high net profit',
    'compositional': 'which pair of customer and household characteristics occur together unusually often there',
}


def goal_prompt(ctx: Context, plant) -> str:
    b = ctx.backend
    context = ' and '.join(f'{a.field} = {a.term}' for a in plant.context)
    dev = sorted(b.deviation(tuple(plant.context)).items(), key=lambda x: -x[1])[:15]
    table = '\n'.join(f'- {a.field} {a.op} {a.term}: over-representation {w:.3f}' for a, w in dev)
    return (f'An analyst says: "I am looking at sales where {context}. I want to find {GOAL_TEXT[plant.kind]}."\n\n'
            'Attributes of the table:\n' + schema_text(b) +
            f'\n\nInside that context, the most over-represented values relative to the whole table are:\n{table}\n\n'
            'Propose the subsets of rows (conjunctions of filters, including the context filters) that answer '
            'the analyst. ' + FORMAT)


def m_llm_log(ctx: Context, k: int) -> list[Scored]:
    caller = ctx.resources.get('llm')
    if caller is None:
        return []
    return _dedupe(parse(caller(log_prompt(ctx)), set(ctx.backend.cat + ctx.backend.num)), k)


def m_llm_goal(ctx: Context, k: int) -> list[Scored]:
    caller, plant = ctx.resources.get('llm'), ctx.resources.get('oracle_plant')
    if caller is None or plant is None:
        return []
    return _dedupe(parse(caller(goal_prompt(ctx, plant)), set(ctx.backend.cat + ctx.backend.num)), k)
