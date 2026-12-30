"""Next-query sequence models as destination predictors (Meduri et al. TODS 2021; Lai et al. EDBT 2023).

Each step of a session becomes one token: `filter|field|op|term`, `relax|field`,
`group|field`, `back` or `typo`. A model predicts the next token from the
tokens so far. To propose destinations it rolls the session forward by beam
search (width 8, depth <= 4), applying each predicted action to the current
state; the distinct states reached are the candidates, scored by their best
cumulative log-probability.

Models:
- `markov`: interpolated 3-gram / 2-gram / 1-gram with add-0.1 smoothing;
- `gru`: embedding 64, one GRU layer of 128;
- `transformer`: 2 causal layers, d_model 64, 4 heads.

Training data comes from separate planted databases (seeds 200-209), so test
databases are never seen. Two copies of each model are trained, one on G1
sessions (all beta) and one on G2 sessions. At test time the default method
uses the copy trained on the *other* family (cross-family). The `*_same`
variants use the same family and only check for overfitting to the simulator.

    python -m tpcds_destinations.sequence train --out artifacts/seqmodels-v1 --seeds 200 ... 209
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import json
import math
from pathlib import Path
import sys

import numpy as np

from query_data_predictor.react_ida_gonogo import Atom
from .methods import Context, Scored, _clean, _dedupe, _norm

BOS, UNK = '<s>', '<unk>'
BEAM, DEPTH = 8, 4
TRAIN_BETAS = [2.0, 3.0, 3.87, 4.0, 6.0, math.inf]


def step_token(prev_filters, step) -> str:
    if step.action_type == 'start':
        return BOS
    if step.typo:
        return 'typo'
    if step.action_type == 'back':
        return 'back'
    if step.action_type == 'group':
        return f'group|{step.grouping[0] if step.grouping else step.field}'
    if step.action_type == 'relax':
        return f'relax|{step.field}'
    new = [a for a in step.filters if a not in prev_filters]
    a = new[0] if new else next(a for a in step.filters if a.field == step.field)
    return f'filter|{a.field}|{a.op}|{a.term}'


def session_tokens(steps) -> list[str]:
    out, prev = [], ()
    for s in steps:
        out.append(step_token(prev, s))
        if not s.typo:
            prev = s.filters
    return out


def apply_token(state: tuple, stack: list, tok: str) -> tuple[tuple, list] | None:
    """Apply a predicted action to (state, back-stack); None if it does not apply."""
    if tok in (BOS, UNK, 'typo') or tok.startswith('group|'):
        return state, stack
    if tok == 'back':
        if len(stack) < 2:
            return None
        stack = stack[:-1]
        return stack[-1], stack
    parts = tok.split('|')
    s = {a.field: a for a in state}
    if parts[0] == 'relax':
        if parts[1] not in s:
            return None
        s.pop(parts[1])
    elif parts[0] == 'filter':
        s[parts[1]] = Atom(parts[1], parts[2], parts[3])
    else:
        return None
    new = _norm(tuple(s.values()))
    return new, stack + [new]


# ------------------------------------------------------------------ models

class Markov:
    def __init__(self, order=3, alpha=0.1):
        self.order, self.alpha = order, alpha
        self.counts = [defaultdict(Counter) for _ in range(order)]
        self.vocab: list[str] = []

    def fit(self, seqs):
        self.vocab = sorted({t for s in seqs for t in s} | {UNK})
        for s in seqs:
            for i in range(1, len(s)):
                for n in range(self.order):
                    ctx = tuple(s[max(0, i - n):i]) if n else ()
                    self.counts[n][ctx][s[i]] += 1
        return self

    def next_logprobs(self, seq) -> dict[str, float]:
        weights = [0.2, 0.3, 0.5][:self.order]
        V = len(self.vocab)
        probs = np.zeros(V)
        idx = {t: i for i, t in enumerate(self.vocab)}
        for n, w in enumerate(weights):
            ctx = tuple(seq[max(0, len(seq) - n):]) if n else ()
            c = self.counts[n].get(ctx)
            if not c:
                probs += w / V
                continue
            total = sum(c.values()) + self.alpha * V
            p = np.full(V, self.alpha / total)
            for t, k in c.items():
                p[idx[t]] += k / total
            probs += w * p
        probs /= probs.sum()
        return dict(zip(self.vocab, np.log(probs)))

    def to_json(self):
        return {'order': self.order, 'alpha': self.alpha, 'vocab': self.vocab,
                'counts': [[[list(k), dict(v)] for k, v in level.items()] for level in self.counts]}

    @classmethod
    def from_json(cls, d):
        m = cls(d['order'], d['alpha'])
        m.vocab = d['vocab']
        m.counts = [defaultdict(Counter, {tuple(k): Counter(v) for k, v in level}) for level in d['counts']]
        return m


def _torch_model(kind: str, V: int):
    import torch
    from torch import nn

    class GRU(nn.Module):
        def __init__(self):
            super().__init__()
            self.emb = nn.Embedding(V, 64)
            self.rnn = nn.GRU(64, 128, batch_first=True)
            self.out = nn.Linear(128, V)

        def forward(self, x):
            h, _ = self.rnn(self.emb(x))
            return self.out(h)

    class Transformer(nn.Module):
        def __init__(self, max_len=64):
            super().__init__()
            self.emb = nn.Embedding(V, 64)
            self.pos = nn.Embedding(max_len, 64)
            layer = nn.TransformerEncoderLayer(64, 4, 128, dropout=0.1, batch_first=True)
            self.enc = nn.TransformerEncoder(layer, 2)
            self.out = nn.Linear(64, V)

        def forward(self, x):
            L = x.shape[1]
            pos = torch.arange(L, device=x.device).unsqueeze(0)
            mask = torch.triu(torch.full((L, L), float('-inf'), device=x.device), diagonal=1)
            return self.out(self.enc(self.emb(x) + self.pos(pos), mask=mask))

    return GRU() if kind == 'gru' else Transformer()


class Neural:
    MAX_LEN = 64

    def __init__(self, kind: str, vocab: list[str], state_dict=None):
        import torch
        self.kind, self.vocab = kind, vocab
        self.idx = {t: i for i, t in enumerate(vocab)}
        self.net = _torch_model(kind, len(vocab))
        if state_dict is not None:
            self.net.load_state_dict(state_dict)
        self.net.eval()
        self._torch = torch

    def encode(self, seq):
        ids = [self.idx.get(t, self.idx[UNK]) for t in seq][-self.MAX_LEN:]
        return ids

    def fit(self, seqs, epochs=8, seed=0):
        torch = self._torch
        torch.manual_seed(seed)
        torch.set_num_threads(8)
        data = [self.encode(s) for s in seqs if len(s) > 1]
        opt = torch.optim.Adam(self.net.parameters(), lr=2e-3)
        loss_fn = torch.nn.CrossEntropyLoss(ignore_index=-100)
        rng = np.random.default_rng(seed)
        self.net.train()
        for _ in range(epochs):
            order = rng.permutation(len(data))
            for b in range(0, len(order), 64):
                batch = [data[i] for i in order[b:b + 64]]
                L = max(len(s) for s in batch)
                x = torch.zeros((len(batch), L - 1), dtype=torch.long)
                y = torch.full((len(batch), L - 1), -100, dtype=torch.long)
                for i, s in enumerate(batch):
                    x[i, :len(s) - 1] = torch.tensor(s[:-1])
                    y[i, :len(s) - 1] = torch.tensor(s[1:])
                logits = self.net(x)
                loss = loss_fn(logits.reshape(-1, logits.shape[-1]), y.reshape(-1))
                opt.zero_grad()
                loss.backward()
                opt.step()
        self.net.eval()
        return self

    def next_logprobs(self, seq) -> dict[str, float]:
        torch = self._torch
        with torch.no_grad():
            x = torch.tensor([self.encode(seq)], dtype=torch.long)
            lp = torch.log_softmax(self.net(x)[0, -1], dim=-1).numpy()
        return dict(zip(self.vocab, lp))


def nll(model, seqs) -> float:
    total, n = 0.0, 0
    for s in seqs:
        for i in range(1, len(s)):
            lp = model.next_logprobs(s[:i])
            total -= lp.get(s[i], lp.get(UNK, -20.0))
            n += 1
    return total / max(n, 1)


# --------------------------------------------------------------- loading

@lru_cache(maxsize=16)
def load_model(models_dir: str, kind: str, family: str):
    import torch
    d = Path(models_dir)
    if kind == 'markov':
        return Markov.from_json(json.loads((d / f'markov_{family}.json').read_text()))
    vocab = json.loads((d / f'vocab_{family}.json').read_text())
    torch.set_num_threads(1)
    return Neural(kind, vocab, torch.load(d / f'{kind}_{family}.pt', weights_only=True))


def rollout(model, steps, k: int) -> list[Scored]:
    tokens = session_tokens(steps)
    state, stack = (), [()]
    for s in steps[1:]:
        if s.typo:
            continue
        if s.action_type == 'back':
            stack = stack[:-1] or [()]
            state = _norm(_clean(s.filters))
        else:
            state = _norm(_clean(s.filters))
            stack = stack + [state]
    current = state
    beams = [(0.0, tokens, state, stack)]
    found: dict[tuple, float] = {}
    for _ in range(DEPTH):
        expanded = []
        for lp, seq, st, sk in beams:
            nxt = model.next_logprobs(seq)
            for tok, l in sorted(nxt.items(), key=lambda x: -x[1])[:BEAM]:
                res = apply_token(st, sk, tok)
                if res is None:
                    continue
                st2, sk2 = res
                expanded.append((lp + l, seq + [tok], st2, sk2))
        expanded.sort(key=lambda x: -x[0])
        beams = expanded[:BEAM]
        for lp, _, st, _ in beams:
            if st and st != current:
                found[st] = max(found.get(st, -math.inf), lp)
    ranked = sorted(found.items(), key=lambda x: (-x[1], str(x[0])))
    return _dedupe([(d, math.exp(lp)) for d, lp in ranked], k)


def _method(kind: str, same: bool):
    def m(ctx: Context, k: int) -> list[Scored]:
        models_dir = ctx.resources.get('models_dir')
        family = ctx.resources.get('family', 'G1')
        if not models_dir:
            return []
        train_family = family if same else ('G2' if family == 'G1' else 'G1')
        return rollout(load_model(models_dir, kind, train_family), ctx.history, k)
    return m


m_markov, m_gru, m_transformer = _method('markov', False), _method('gru', False), _method('transformer', False)
m_markov_same, m_gru_same, m_transformer_same = _method('markov', True), _method('gru', True), _method('transformer', True)


# ----------------------------------------------------------------- train

def _train_sessions(sf, seeds, gen, reps):
    from .backend import open_db
    from .data import build
    from .run import _code
    from .trajectories import GenConfig, Simulator, block_targets

    out = {'G1': [], 'G2': []}
    for seed in seeds:
        db = str(build(sf, seed))
        backend, scorer = open_db(db)
        sim = Simulator(backend.atoms, scorer.jaccard, seed)
        settings = [('G1', b) for b in TRAIN_BETAS] + [('G2', math.nan)]
        for fam, beta in settings:
            cfg = GenConfig(**{**gen, 'family': fam, 'beta': beta})
            for r in range(reps):
                for i, p in enumerate(block_targets(scorer.plants, 'unique', 0, [seed, r, 7])):
                    s = sim.run(f't{i}', p, cfg, [seed, _code(fam), _code(beta), r, i, 99])
                    last = s.arrival if s.arrival is not None else len(s.steps) - 1
                    out[fam].append(session_tokens(s.steps[:last + 1]))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='Train next-query sequence models on simulated sessions')
    sub = ap.add_subparsers(dest='cmd', required=True)
    t = sub.add_parser('train')
    t.add_argument('--out', type=Path, required=True)
    t.add_argument('--sf', type=float, default=1.0)
    t.add_argument('--seeds', type=int, nargs='+', default=list(range(200, 210)))
    t.add_argument('--reps', type=int, default=3)
    t.add_argument('--p-back', type=float, default=0.35)
    t.add_argument('--p-typo', type=float, default=0.04)
    t.add_argument('--epochs', type=int, default=8)
    args = ap.parse_args(argv)
    if args.out.exists():
        print(f'{args.out} exists; output directories are never overwritten', file=sys.stderr)
        return 1
    import torch
    gen = {'p_back': args.p_back, 'p_typo': args.p_typo, 'tau': 10.0, 'max_steps': 40}
    data = _train_sessions(args.sf, args.seeds, gen, args.reps)
    args.out.mkdir(parents=True)
    report = {'seeds': args.seeds, 'reps': args.reps, 'gen': gen, 'sessions': {f: len(s) for f, s in data.items()}}
    rng = np.random.default_rng(0)
    for fam, seqs in data.items():
        order = rng.permutation(len(seqs))
        cut = int(0.9 * len(seqs))
        train, val = [seqs[i] for i in order[:cut]], [seqs[i] for i in order[cut:]]
        markov = Markov().fit(train)
        (args.out / f'markov_{fam}.json').write_text(json.dumps(markov.to_json()))
        vocab = markov.vocab
        (args.out / f'vocab_{fam}.json').write_text(json.dumps(vocab))
        report[f'val_nll_markov_{fam}'] = float(nll(markov, val[:200]))
        for kind in ('gru', 'transformer'):
            model = Neural(kind, vocab).fit(train, epochs=args.epochs)
            torch.save(model.net.state_dict(), args.out / f'{kind}_{fam}.pt')
            report[f'val_nll_{kind}_{fam}'] = float(nll(model, val[:200]))
        report[f'tokens_{fam}'] = sum(len(s) for s in seqs)
    (args.out / 'report.json').write_text(json.dumps(report, indent=1))
    print(json.dumps(report, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
