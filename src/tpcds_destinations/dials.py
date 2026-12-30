"""Behaviour dials for the process-model analysts (process_sim.ProcessAnalyst): goal switching,
anomaly response, satisfaction stopping and budget escalation.

Each dial is a small component class in the `DIALS` registry; a new behaviour is a class plus a
registry entry (`register`). `Dials.from_settings` builds the components from the plain dict that
run.py and process_sim record in a cell's config (`process_dials`). With no dials (`None`) the
analyst runs exactly as GP v2 and the beta runs did; every dial draws from its own random stream,
so a dial set to its neutral end (gamma 0, alpha 0, stop `model`, no budget) also leaves the
session unchanged.

Literature values (search-paper lit-review corpus.csv, full-text rows; DIALS.md has the table):

- Goal switching, gamma per step: Baker et al. 2009 (baker2009action) fit gamma 0.25 (Exp. 1)
  and 0.65 (Exp. 2) in goal inference (Fig. 5, Table 2). Switching on subgoals:
  Payne et al. 2007 (payne2007discretionary) p-subgoal 0.1 (p. 28, p. 45).
  Related goals follow Bates 1989 (bates1989design) berrypicking (p. 198). One goal at a
  time: Bramley et al. 2017 (bramley2017formalizing) single global hypothesis (abstract);
  Klahr 2000 (klahr2000exploring) 4.6 hypotheses per session (Table 4.1, p. 64).
- Anomaly response: Dunbar 2000 (dunbar2000scientists) next steps after an unexpected finding:
  replicate .37, further analysis .38, new protocol .09, abandon .17 (p. 53); 8% attributed to a
  new mechanism (p. 52). Trickett et al. 2009 (trickett2009how) about 5 anomalies noticed per
  session (p. 719). Repeated anomalies leading to a goal change: Dunbar 1993 (dunbar1993concept,
  General Discussion); Chinn & Brewer 1993 (chinn1993role) "multiple replications" (pp. 13-26).
- Stopping: Sang et al. 2020 (sang2020simple) linear decreasing threshold, intercept ~80 and slope
  ~-1.8 per turn on a 1-99 scale (A0 .8, delta .018), best fit for 60% of people (pp. 27-31);
  Simon 1955 (simon1955behavioral) aspiration levels (p. 104, p. 110). Charnov 1976
  (charnov1976optimal) marginal value theorem (p. 132, Eq. 4); Constantino & Daw 2015
  (constantino2015learning) recency-weighted average as opportunity cost; Hutchinson et al. 2008
  (hutchinson2008patch) overstaying, 168 s vs 100 s optimal (p. 1339). Seale & Rapoport 1997
  (seale1997sequential) modal cutoff 13 of 40 vs optimal 16 (pp. 228, 234). Maxwell et al. 2015
  (frustration rule) has no full-text extraction in the corpus; k is a design choice.
- Budget: Green's assessment rule V = T + I G, Payne et al. 2007 best fit T = 30 s, G = 18 s
  (p. 28); Hutchinson et al. 2008: each capture adds 19 s (p. 1338). Converted to steps with a
  think time of 6 s per step (Battle & Heer 2019, battle2019characterizing: median 5-7 s, s. 5.2):
  B0 = 5 steps, G = 3 steps. The conversion and the scale schedule are design choices.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import json
import math
from pathlib import Path

import numpy as np

DIALS: dict[str, dict[str, type]] = {'goal': {}, 'anomaly': {}, 'stop': {}, 'budget': {}}

# Dunbar 2000, p. 53: replicate .37, analyse .38, new protocol .09, abandon .17 (sums to 1.01);
# adoption is the 8% "new mechanism" attribution (p. 52). Investigate = analyse + new protocol.
# The non-adopt shares are scaled to .92 so the mix sums to 1.
DUNBAR = {'dismiss': 0.17, 'replicate': 0.37, 'investigate': 0.47}
DUNBAR = {k: 0.92 * v / sum(DUNBAR.values()) for k, v in DUNBAR.items()} | {'adopt': 0.08}
THINK_SECONDS = 6.0  # design choice within Battle & Heer's 5-7 s median think time
GREEN_T, GREEN_G = 30.0, 18.0  # Payne et al. 2007, p. 28
LIFT_ANOMALY = math.log(2.0)  # design choice: an atom at least twice as common in the result as overall


def register(kind: str, name: str):
    """Class decorator: add a component to the registry under DIALS[kind][name]."""
    def deco(cls):
        DIALS[kind][name] = cls
        cls.name = name
        return cls
    return deco


# ----------------------------------------------------------------------- session state

@dataclass
class Track:
    """What the dials know about a session in progress (built by ProcessAnalyst._run_dials)."""
    plants: list  # the database's plants (candidate goals)
    goals: list  # concurrent goals held (k of them); the active one is `active`
    active: object | None  # the plant pursued now (None: undirected)
    t: int = 0  # index of the last step taken
    gains: list = field(default_factory=list)  # g(t) since the last goal change
    best: float = -math.inf
    n_gains: int = 0  # strict improvements of best since the session started
    sightings: dict = field(default_factory=dict)  # anomaly key -> times noticed


def distance(state: dict, plant) -> float:
    """Missing plant predicates plus extra predicates (trajectories.Simulator._distance)."""
    target = {a.field: a for a in plant.atoms}
    return sum(1.0 for f, a in target.items() if state.get(f) != a) + sum(1.0 for f, a in state.items()
                                                                         if target.get(f) != a)


# ----------------------------------------------------------------------- goal process

@register('goal', 'fixed')
class FixedGoal:
    """One goal for the whole session (gamma 0): GP v2's behaviour."""
    def __init__(self, **kw):
        self.k = int(kw.get('concurrent') or 1)

    def initial(self, plant, plants, rng) -> list:
        if plant is None:
            return []
        extra = [p for p in plants if p.plant_id != plant.plant_id]
        if self.k > 1 and extra:
            idx = rng.choice(len(extra), size=min(self.k - 1, len(extra)), replace=False)
            return [plant] + [extra[i] for i in idx]
        return [plant]

    def after_step(self, track: Track, state: dict, subgoal: bool, rng):
        return None


@register('goal', 'switch')
class SwitchingGoal(FixedGoal):
    """Replace the active goal with probability gamma after every step (`on='step'`), or only after a
    step that reaches a subgoal, a newly matched target predicate (`on='subgoal'`; Payne et al.
    2007, p = 0.1 per subgoal, used when gamma is not given). The new goal is `related` (shares a
    predicate with the current state, else a field with the current goal; Bates 1989) or
    `unrelated` (any other plant)."""
    def __init__(self, gamma=None, on='step', goal='unrelated', **kw):
        super().__init__(**kw)
        assert on in ('step', 'subgoal') and goal in ('related', 'unrelated'), (on, goal)
        self.on, self.goal = on, goal
        self.gamma = float(gamma) if gamma is not None else (0.1 if on == 'subgoal' else 0.0)
        assert 0.0 <= self.gamma <= 1.0, self.gamma

    def after_step(self, track: Track, state: dict, subgoal: bool, rng):
        if track.active is None or (self.on == 'subgoal' and not subgoal):
            return None
        if not rng.random() < self.gamma:
            return None
        return self.draw(track, state, rng)

    def draw(self, track: Track, state: dict, rng):
        held = {p.plant_id for p in track.goals}
        others = [p for p in track.plants if p.plant_id not in held]
        if not others:
            return None
        pool = others
        if self.goal == 'related':
            here = set(state.values())
            pool = [p for p in others if here & set(p.atoms)]
            if not pool:
                fields = {a.field for a in track.active.atoms}
                pool = [p for p in others if fields & {a.field for a in p.atoms}] or others
        return pool[int(rng.integers(len(pool)))]


# ----------------------------------------------------------------------- anomaly response

@dataclass
class Anomaly:
    key: str  # plant id, or the atom for an unplanted high-lift atom
    plant: object | None  # the plant it points to (None: no planted cause)
    move: dict | None  # the state after investigating it (one predicate toward it)


@register('anomaly', 'none')
class NoAnomaly:
    def __init__(self, **kw):
        pass

    def detect(self, track, state, env, rng):
        return None


@register('anomaly', 'dunbar')
class AnomalyResponse:
    """Notice an anomaly with probability rho, then dismiss it, replicate it (a `view`), investigate
    it (add its predicate) or adopt its plant as the goal.

    An anomaly is a state within one predicate of a plant that is not the active goal (nearest
    first), or else an available atom with log-lift >= LIFT_ANOMALY in the current result (Env;
    the plant it belongs to, if any). Given noticed, the analyst engages with probability alpha
    (alpha 0 ignores every anomaly, alpha 1 always chases it) and draws its response from the
    engaged part of the mix (Dunbar 2000: replicate, investigate, adopt); otherwise it dismisses.
    The adoption weight is multiplied by the number of times this anomaly has been noticed
    (repeated sightings raise acceptance; design choice after Dunbar 1993 and Chinn & Brewer 1993).
    Undirected sessions can adopt, which gives them a goal late (serendipity)."""
    def __init__(self, alpha=0.0, notice=1.0, mix=None, lift=LIFT_ANOMALY, **kw):
        self.alpha, self.rho, self.lift = float(alpha), float(notice), float(lift)
        assert 0.0 <= self.alpha <= 1.0 and 0.0 <= self.rho <= 1.0, (alpha, notice)
        self.mix = dict(mix or DUNBAR)

    def find(self, track: Track, state: dict, env) -> Anomaly | None:
        held = {p.plant_id for p in track.goals}
        near = [(distance(state, p), i, p) for i, p in enumerate(track.plants) if p.plant_id not in held]
        near = [x for x in near if x[0] <= 1.0]
        if near:
            _, _, p = min(near, key=lambda x: (x[0], x[1]))
            missing = [a for a in p.atoms if state.get(a.field) != a]
            fields = {a.field for a in p.atoms}
            if missing:  # add (or pivot to) the plant's missing predicate
                move = {**state, missing[0].field: missing[0]}
            elif set(state) - fields:  # one predicate too many: drop it
                move = {f: a for f, a in state.items() if f in fields}
            else:
                move = None
            return Anomaly(p.plant_id, p, move)
        if env is None:
            return None
        lift = env.log_lift(state)
        if not lift:
            return None
        atom = max(lift, key=lambda a: (lift[a], str(a)))
        if lift[atom] < self.lift:
            return None
        owner = next((p for p in track.plants if atom in p.atoms and p.plant_id not in held), None)
        return Anomaly(owner.plant_id if owner else str(atom), owner, {**state, atom.field: atom})

    def detect(self, track: Track, state: dict, env, rng):
        """(anomaly, response) or None; response in dismiss, replicate, investigate, adopt."""
        if self.alpha <= 0.0:  # alpha 0 ignores anomalies; nothing is drawn, so the session is unchanged
            return None
        a = self.find(track, state, env)
        if a is None or not rng.random() < self.rho:
            return None
        n = track.sightings[a.key] = track.sightings.get(a.key, 0) + 1
        if not rng.random() < self.alpha:
            return a, 'dismiss'
        w = {'replicate': self.mix.get('replicate', 0.0),
             'investigate': self.mix.get('investigate', 0.0) if a.move is not None else 0.0,
             'adopt': self.mix.get('adopt', 0.0) * n if a.plant is not None else 0.0}
        tot = sum(w.values())
        if tot <= 0:
            return a, 'dismiss'
        keys = list(w)
        r = keys[rng.choice(len(keys), p=np.array([w[k] for k in keys]) / tot)]
        return a, r


# ----------------------------------------------------------------------- stop rules

class StopRule:
    """Base: a rule sees g(t) after every step and may end the session (the analyst accepts the
    current state). Rules other than `model` replace the model's own ending (its `stop` action and
    drawn length); the step cap and arrival still end a session."""
    replaces_model = True

    def __init__(self, **kw):
        self.horizon = None

    def reset(self, horizon: int):
        self.horizon = horizon

    def update(self, track: Track, g: float, gained: bool) -> bool:
        return False

    def goal_changed(self):
        """The active goal changed (a switch or an adoption); gains restart from the new goal."""


@register('stop', 'model')
class ModelStop(StopRule):
    """The model's `stop`, its drawn length, the cap and arrival (GP v2)."""
    replaces_model = False


@register('stop', 'aspiration')
class Aspiration(StopRule):
    """Stop when g(t) >= A0 - delta * t (Sang et al. 2020: A0 .8, delta .018; Simon 1955)."""
    def __init__(self, a0=0.8, delta=0.018, **kw):
        super().__init__()
        self.a0, self.delta = float(a0), float(delta)

    def update(self, track, g, gained):
        return track.t >= 1 and g >= self.a0 - self.delta * track.t


@register('stop', 'frustration')
class Frustration(StopRule):
    """Stop after k steps in a row without a gain (Maxwell et al. 2015; k is a design choice)."""
    def __init__(self, k=5, **kw):
        super().__init__()
        self.k = int(k)
        self.run = 0

    def reset(self, horizon):
        super().reset(horizon)
        self.run = 0

    def update(self, track, g, gained):
        self.run = 0 if gained else self.run + 1
        return self.run >= self.k

    def goal_changed(self):
        self.run = 0


@register('stop', 'mvt')
class MarginalValue(StopRule):
    """Leave when the recent gain rate (rise of the best g over the last w steps, per step) falls
    below the session's average rate (rise since the start, per step), or is zero (Charnov 1976;
    Constantino & Daw 2015). Checked from step w on; w is a design choice."""
    def __init__(self, w=3, **kw):
        super().__init__()
        self.w = int(w)
        self.best: list[float] = []

    def reset(self, horizon):
        super().reset(horizon)
        self.best = []

    def update(self, track, g, gained):
        self.best.append(max(g, self.best[-1]) if self.best else g)
        t = len(self.best) - 1
        if t < self.w:
            return False
        recent = (self.best[-1] - self.best[-1 - self.w]) / self.w
        average = (self.best[-1] - self.best[0]) / t
        return recent <= 0.0 or recent < average

    def goal_changed(self):
        self.best = []


@register('stop', 'cutoff')
class Cutoff(StopRule):
    """Explore the first fraction c of the horizon (the step cap), then stop at the first state
    better than every state seen while exploring (Seale & Rapoport 1997: modal cutoff 13 of 40,
    c = .325; optimal 16 of 40)."""
    def __init__(self, c=0.325, **kw):
        super().__init__()
        self.c = float(c)
        self.explore_best = -math.inf
        self.n = 0

    def reset(self, horizon):
        super().reset(horizon)
        self.explore_best, self.n = -math.inf, 0

    def update(self, track, g, gained):
        self.n += 1
        if self.n <= self.c * self.horizon:
            self.explore_best = max(self.explore_best, g)
            return False
        return g > self.explore_best


# ----------------------------------------------------------------------- budget

@register('budget', 'none')
class NoBudget:
    replaces_model = False

    def __init__(self, **kw):
        pass

    def reset(self):
        pass

    def exhausted(self, steps: int, n_gains: int) -> bool:
        return False

    def scale(self, n_gains: int) -> float | None:
        return None


@register('budget', 'green')
class GreenBudget(NoBudget):
    """Green's rule (Payne et al. 2007): the session may take b0 + g * (gains so far) steps; it
    stops when it has used them. Defaults convert T = 30 s and G = 18 s at 6 s per step (design
    choice): b0 = 5, g = 3. g = 0 is a fixed budget. Replaces the model's own ending, like the stop
    rules. With `scale`, a scale level s_t = min(1, s0 * 2^gains) is recorded per step and the
    analyst sees its result size on a sample of that share of rows (Kersten et al. 2011; SciBORQ;
    the schedule is a design choice)."""
    replaces_model = True

    def __init__(self, b0=None, g=None, scale=False, s0=0.1, **kw):
        self.b0 = int(round(GREEN_T / THINK_SECONDS)) if b0 is None else int(b0)
        self.g = int(round(GREEN_G / THINK_SECONDS)) if g is None else int(g)
        self.use_scale, self.s0 = bool(scale), float(s0)

    def exhausted(self, steps, n_gains):
        return steps >= self.b0 + self.g * n_gains

    def scale(self, n_gains):
        return min(1.0, self.s0 * 2.0 ** n_gains) if self.use_scale else None


# ----------------------------------------------------------------------- bundle

DEFAULTS = dict(gamma=None, switch_on='step', switch_goal='unrelated', concurrent=1, alpha=None, notice=1.0,
                stop='model', stop_params=None, budget=None, budget_params=None)


def normalise(settings: dict | None) -> dict | None:
    """The settings with defaults filled; None when every dial is off (GP v2 behaviour)."""
    if not settings:
        return None
    s = {**DEFAULTS, **{k: v for k, v in settings.items() if v is not None}}
    unknown = set(s) - set(DEFAULTS)
    assert not unknown, f'unknown dial settings {unknown}'
    return s


def _params(d) -> str:
    d = parse_params(d) if isinstance(d, str) else d
    return (':' + ','.join(f'{k}={v}' for k, v in sorted(d.items()))) if d else ''


def label(settings: dict | None) -> str:
    """A short, stable name of a dial setting for cell keys ('off' when there are none)."""
    s = normalise(settings)
    if s is None:
        return 'off'
    parts = []
    if s['gamma'] is not None or s['switch_on'] != 'step':
        parts.append(f"g{s['gamma']}{'s' if s['switch_on'] == 'subgoal' else ''}"
                     f"{'R' if s['switch_goal'] == 'related' else 'U'}")
    if int(s['concurrent']) != 1:
        parts.append(f"k{s['concurrent']}")
    if s['alpha'] is not None:
        parts.append(f"a{s['alpha']}" + (f"n{s['notice']}" if s['notice'] != 1.0 else ''))
    if s['stop'] != 'model':
        parts.append(s['stop'] + _params(s['stop_params']))
    if s['budget']:
        parts.append(s['budget'] + _params(s['budget_params']))
    return '_'.join(parts) or 'neutral'


class Dials:
    """The four components of one analyst, built from settings (see normalise)."""

    def __init__(self, goal, anomaly, stop, budget, settings):
        self.goal, self.anomaly, self.stop, self.budget = goal, anomaly, stop, budget
        self.settings = settings

    @property
    def replaces_model(self) -> bool:
        return self.stop.replaces_model or self.budget.replaces_model

    @property
    def needs_gain(self) -> bool:
        return self.stop.name != 'model' or self.budget.name != 'none' or getattr(self.goal, 'on', '') == 'subgoal'

    @classmethod
    def from_settings(cls, settings: dict | None) -> 'Dials | None':
        s = normalise(settings)
        if s is None:
            return None
        if s['gamma'] is not None or s['switch_on'] != 'step':
            goal = DIALS['goal']['switch'](gamma=s['gamma'], on=s['switch_on'], goal=s['switch_goal'],
                                           concurrent=s['concurrent'])
        else:
            goal = DIALS['goal']['fixed'](concurrent=s['concurrent'])
        anomaly = DIALS['anomaly']['dunbar' if s['alpha'] is not None else 'none'](alpha=s['alpha'] or 0.0,
                                                                                   notice=s['notice'])
        stop = DIALS['stop'][s['stop']](**(s['stop_params'] or {}))
        budget = DIALS['budget'][s['budget'] or 'none'](**(s['budget_params'] or {}))
        return cls(goal, anomaly, stop, budget, s)


def parse_params(text: str | None) -> dict | None:
    """'a0=0.8,delta=0.018' -> {'a0': 0.8, 'delta': 0.018} (numbers where they parse)."""
    if not text:
        return None
    out = {}
    for part in text.split(','):
        k, v = part.split('=')
        try:
            out[k.strip()] = float(v) if any(c in v for c in '.e') or v.strip() in ('inf', 'nan') else int(v)
        except ValueError:
            out[k.strip()] = {'true': True, 'false': False}.get(v.strip().lower(), v.strip())
    return out


def add_arguments(ap, prefix: str = '--process-'):
    """The dial flags (run.py uses --process-*, process_sim generate uses bare names)."""
    ap.add_argument(f'{prefix}gamma', type=float, help='goal switch hazard per step (dials.SwitchingGoal)')
    ap.add_argument(f'{prefix}switch-on', choices=['step', 'subgoal'], help='switch every step or on a subgoal')
    ap.add_argument(f'{prefix}switch-goal', choices=['related', 'unrelated'], help='where a new goal comes from')
    ap.add_argument(f'{prefix}concurrent', type=int, help='goals held at once (default 1)')
    ap.add_argument(f'{prefix}alpha', type=float, help='anomaly engagement (dials.AnomalyResponse)')
    ap.add_argument(f'{prefix}notice', type=float, help='probability of noticing an anomaly (rho, default 1)')
    ap.add_argument(f'{prefix}stop', choices=sorted(DIALS['stop']), help='stop rule family (default model)')
    ap.add_argument(f'{prefix}stop-params', help="stop rule parameters, e.g. 'a0=0.8,delta=0.018'")
    ap.add_argument(f'{prefix}budget', choices=[n for n in DIALS['budget'] if n != 'none'], help="Green's rule")
    ap.add_argument(f'{prefix}budget-params', help="budget parameters, e.g. 'b0=5,g=3'")
    ap.add_argument(f'{prefix}preset', help='a named dial preset (presets/<name>.json, see DIALS.md)')


def settings_from_args(args, prefix: str = 'process_') -> dict | None:
    g = lambda k: getattr(args, prefix + k, None)  # noqa: E731
    s = dict(gamma=g('gamma'), switch_on=g('switch_on'), switch_goal=g('switch_goal'), concurrent=g('concurrent'),
             alpha=g('alpha'), notice=g('notice'), stop=g('stop'), stop_params=parse_params(g('stop_params')),
             budget=g('budget'), budget_params=parse_params(g('budget_params')))
    s = {k: v for k, v in s.items() if v is not None}
    return s or None


PRESETS = Path(__file__).resolve().parents[2] / 'presets'
# preset key -> argparse dest, per CLI (run.py uses process_*, process_sim generate bare names)
_ALIASES = {'process_': {'share': 'process_share', 'strategy': 'process_strategy'},
            '': {'share': 'directed_share', 'strategy': 'strategy'}}


def load_preset(name: str) -> dict:
    """presets/<name>.json (or a path): a bundle of settings, see DIALS.md."""
    p = Path(name)
    if not p.suffix:
        p = PRESETS / f'{name}.json'
    d = json.loads(p.read_text())
    if d.get('model') and not Path(d['model']).is_absolute():
        d['model'] = str(PRESETS.parent / d['model'])
    return d


def apply_preset(args, prefix: str = 'process_') -> dict | None:
    """Fill the arguments a preset sets and the command line left unset; returns the preset."""
    name = getattr(args, prefix + 'preset', None)
    if not name:
        return None
    d = load_preset(name)
    for k, v in d.items():
        if k in ('description', 'sources'):
            continue
        dest = _ALIASES[prefix].get(k, prefix + k)
        if not hasattr(args, dest):
            raise ValueError(f'preset {name}: no option for {k} ({dest})')
        cur = getattr(args, dest)
        if cur is None:
            if k == 'model':
                v = Path(v)
            setattr(args, dest, v)
    return d


# ----------------------------------------------------------------------- literature base model

# A hand-specified model in the format of query_data_predictor.process_model (ProcessModel.to_json):
# two strategies (theorist, experimenter) of one mode each, actions independent of the previous
# action and result size, semi-Markov lengths. Every number is cited or marked as a design choice
# (DIALS.md has the provenance table).
LIT = dict(
    # Klahr 2000, Table 4.2 (p. 67): 7 theorists, 13 experimenters of 20 participants
    strategy_mix={'theorist': 7 / 20, 'experimenter': 13 / 20},
    # Klahr 2000, Table 4.2: experiments per participant, theorists 9.3, experimenters 18.4
    mean_experiments={'theorist': 9.3, 'experimenter': 18.4},
    length_sigma=0.5,  # design choice (log-normal spread)
    # Klahr 2000, Table 4.2: experiments without a stated hypothesis, 0.8 of 9.3 and 6.1 of 18.4;
    # read as data-driven displays (group) -- the mapping is a design choice
    group_share={'theorist': 0.8 / 9.3, 'experimenter': 6.1 / 18.4},
    backtrack_share=0.10,  # design choice (Battle & Heer 2019: 51% of trees branch, s. 6.2; no rate)
    # Rieh & Xie 2006, Tables 2-3: of 2,109 reformulations, content 80.3% (parallel 51.4%,
    # specification 29.1%, generalization 15.8%, synonym 3.7%), format 14.4%, resource 2.8%,
    # undefined 2.5%. Mapping (design choice): parallel -> pivot, specification -> add,
    # generalization -> drop, synonym -> tune, format -> view (re-issue the display),
    # resource -> switch, undefined -> jump.
    reformulation={'pivot': 0.803 * 0.514, 'add': 0.803 * 0.291, 'drop': 0.803 * 0.158, 'tune': 0.803 * 0.037,
                   'view': 0.144, 'switch': 0.028, 'jump': 0.025},
    # Klahr 2000, Table 4.2: directed share = experiments with a hypothesis, 1 - 0.8/9.3 and 1 - 6.1/18.4
    # (used only when the run does not set --process-share)
    directed_share={'theorist': 1 - 0.8 / 9.3, 'experimenter': 1 - 6.1 / 18.4},
    # progress labels (only read when beta is None): design choice
    progress={'theorist': [0.6, 0.3, 0.1], 'experimenter': [0.4, 0.4, 0.2]},
)


def literature_action_mix(strategy: str) -> dict:
    ref = LIT['reformulation']
    rest = 1.0 - LIT['group_share'][strategy] - LIT['backtrack_share']
    tot = sum(ref.values())
    mix = {a: rest * v / tot for a, v in ref.items()}
    mix['group'] = LIT['group_share'][strategy]
    mix['backtrack'] = LIT['backtrack_share']
    return mix


def literature_model_spec() -> dict:
    """The literature base model as ProcessModel JSON (presets/literature.json)."""
    from query_data_predictor.exploration_logs import ACTIONS, CHANNELS
    sizes = CHANNELS['size'] + ['unknown']
    names = ['theorist', 'experimenter']
    act = np.zeros((2, len(sizes), len(ACTIONS), len(ACTIONS)))
    for i, s in enumerate(names):
        for a, p in literature_action_mix(s).items():
            act[i, :, :, ACTIONS.index(a)] = p
    act /= act.sum(-1, keepdims=True)
    sig = LIT['length_sigma']
    # L counts the first step: L = experiments + 1; E[L] = exp(mu + sigma^2 / 2)
    theta = [[[math.log(LIT['mean_experiments'][s] + 1) - sig ** 2 / 2, math.log(sig)] for s in names]]
    return dict(k=1, strategies=2, tied=False, datasets=['literature'], actions=ACTIONS, size_inputs=sizes,
                channels={'progress': CHANNELS['progress']}, pi=[[LIT['strategy_mix'][s] for s in names]],
                A=[np.eye(2).tolist()], act=act.tolist(), emit={'progress': [LIT['progress'][s] for s in names]},
                env=None, env_first=None, length_model='semimarkov',
                length=dict(family='lognormal', prior=2.0, theta=theta),
                strategy_names=names, directed_share=[LIT['directed_share'][s] for s in names],
                provenance='tpcds_destinations.dials.LIT; DIALS.md')
