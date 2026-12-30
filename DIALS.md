# Behaviour dials

The process-model analysts (`process_sim.ProcessAnalyst`, family `GP`) have four behaviour dials
besides the rationality beta (`--process-rationality`). Each is a component in
`src/tpcds_destinations/dials.py`; a new behaviour is a class plus an entry in the `DIALS`
registry (`@register('stop', 'name')`). Every dial is off by default (`None`), and with every dial
off the sessions and points are byte-identical to GP v2 and the beta runs (tests/test_dials.py
checks seed-999 digests taken at `758e8f6`; a dev cell of `gp-beta-dev1` and its generated
sessions were also rerun and matched exactly). The dials draw from their own random stream, so a
dial at its neutral end (gamma 0, alpha 0, stop `model`, no budget) also changes nothing.

Sources are works read in full in the companion scoping review (`docs/scoping-review.pdf`), cited
by key and page. A value marked **design choice** is ours, not the literature's.

## Flags

`run.py` takes `--process-<flag>`; `process_sim generate` takes `--<flag>`.

| Flag | Meaning | Default |
|---|---|---|
| `gamma` | goal switch hazard per step | off (one fixed goal) |
| `switch-on` | `step`, or `subgoal` (switch only after a newly matched target predicate) | `step` |
| `switch-goal` | new goal `related` (shares a predicate with the current state, else a field with the current goal) or `unrelated` (any other plant) | `unrelated` |
| `concurrent` | goals held at once; the analyst pursues the nearest | 1 |
| `alpha` | anomaly engagement: 0 ignores anomalies, 1 always chases them | off |
| `notice` | rho, probability of noticing an anomaly that is there | 1 |
| `stop` | `model`, `aspiration`, `frustration`, `mvt`, `cutoff` | `model` |
| `stop-params` | e.g. `a0=0.8,delta=0.018`, `k=5`, `w=3`, `c=0.325` | see below |
| `budget` | `green` (Green's rule) | off |
| `budget-params` | `b0=5,g=3` (and `scale=true,s0=0.1`) | b0 5, g 3 |
| `preset` | a bundle in `presets/<name>.json` | none |
| `strategy` | every session uses this strategy of the model | none |

The cell's `config.json` records the flags and `gen.process_dials` (the normalised settings);
`gp_eval` keys cells by `dials.label(...)` ('off' without dials).

## The dials

**Goal switching** (`FixedGoal`, `SwitchingGoal`). After each step that does not end the session, a
directed session replaces its active goal with probability gamma (`step`), or, with `subgoal`,
only after a step that brings it closer to the goal than ever before (p = gamma, or 0.1 if gamma is
not given). gamma 0 is today's fixed goal; gamma 1 switches after every step.
Recorded: `Step.goal` (the plant pursued when the step was taken), `SimSession.goals` as
(step, plant) pairs (the plant is active after that step is observed), `switch` events.

**Anomaly response** (`AnomalyResponse`). Before each step the analyst looks at its current display.
An anomaly is a state within one predicate of a plant that is not one of its goals (nearest first),
or else an available atom with lift >= 2 in the result (design choice; `Env.log_lift`; it points to
the plant whose description contains it, if any). It is noticed with probability rho. Given
noticed, the analyst engages with probability alpha, else dismisses it. Engaged responses are drawn
from the Dunbar mix without its dismiss share: replicate (the step is a `view`), investigate (the
step adds, pivots to or drops the predicate that leads to it), or adopt (its plant becomes the active
goal; undirected sessions acquire a goal this way). The adoption weight is multiplied by the number
of times this anomaly has been noticed (design choice). Recorded: `noticed`, `dismiss`,
`replicate`, `investigate`, `adopt` events with their step.

**Stop rules** (`StopRule` subclasses). g(t) is the row Jaccard of the current state with the active
goal; without a goal it is 1 - 1/lift of the most over-represented atom in the result (0 when none;
design choice). Rules other than `model` replace the model's own ending (its `stop` action is
redrawn and its drawn length ignored); the step cap and arrival still end a session. The step at
which a rule fires is `SimSession.satisfied_at`, the state it accepted.

| Family | Rule | Default |
|---|---|---|
| `model` | the model's `stop`, drawn length, cap, arrival (GP v2) | |
| `aspiration` | stop when g(t) >= a0 - delta t | a0 0.8, delta 0.018 |
| `frustration` | stop after k steps in a row without a gain (g above its best so far) | k 5 |
| `mvt` | from step w on, leave when the best g rose less over the last w steps (per step) than over the whole session (per step), or not at all | w 3 |
| `cutoff` | explore the first c of the step cap, then stop at the first state better than any seen while exploring | c 0.325 |

Endpoints: `aspiration` with a0 0 accepts the first state (myopic satisficing); with a0 above 1 and
delta 0 it is never satisfied and runs to the cap.

**Budget** (`GreenBudget`). Green's assessment rule: the session may take b0 + g x (gains so far)
steps and stops when they are used up (`end = budget`). g 0 is a fixed budget; g > 0 escalates.
Like the stop rules it replaces the model's ending. With `scale=true` a scale level
s_t = min(1, s0 x 2^gains) is recorded per step (`Step.scale`) and the analyst sees its result size
on that share of rows (the size bin the model conditions on).

## Literature values

| Dial | Value | Source | Status |
|---|---|---|---|
| gamma | 0.25 per step (Exp. 1), 0.65 (Exp. 2), goal-change prior fitted to people's goal inferences | baker2009action, Fig. 5 and Table 2 | literature |
| switch on subgoal | p = 0.1 per subgoal | payne2007discretionary, p. 28 (Exp. 2), p. 45 (Exp. 4) | literature |
| switches per time | about 7 per 10 minutes | payne2007discretionary, p. 21 | literature (not used directly) |
| related goals | the query shifts in part or whole (berrypicking) | bates1989design, pp. 197-198 | literature (rule is a design choice) |
| concurrent goals | one global hypothesis at a time | bramley2017formalizing, abstract | literature (k = 1) |
| hypotheses per session | 4.6 | klahr2000exploring, Table 4.1, p. 64 | literature (not used) |
| response mix | replicate .37, further analysis .38, new protocol .09, abandon .17 | dunbar2000scientists, p. 53 | literature |
| adoption | 8% of unexpected findings attributed to a new mechanism | dunbar2000scientists, p. 52 | literature |
| mix construction | investigate = analysis + new protocol; non-adopt shares scaled to .92: dismiss .155, replicate .337, investigate .428, adopt .08 | | design choice |
| anomalies noticed | about 5 per session | trickett2009how, p. 719 | literature (rho = 1 default is a design choice; the sweep reports noticed per session) |
| unexpected findings | 52% of results (40-60% across labs) | dunbar2000scientists, p. 52 | literature (not used) |
| repeated sightings | inconsistent data discounted at first, accepted when repeated | dunbar1993concept (General Discussion); chinn1993role, pp. 13-26; fugelsang2004theory (abstract only) | literature; the multiplicative weight is a design choice |
| unplanned discoveries | 10 of 17 major astronomy discoveries unexpected | norris2017discovering (abstract-level row) | literature (not used) |
| anomaly threshold | lift >= 2 | | design choice |
| aspiration | a0 .8, delta .018 per step (intercept ~80, slope ~-1.8 per turn on 1-99); best fit for 60% of people | sang2020simple, pp. 27-31 | literature |
| aspiration levels | first satisfactory alternative | simon1955behavioral, pp. 104, 110 | literature |
| frustration | frustration-point rule matches real stopping better than fixed depth | maxwell2015searching (abstract-level row, no full text) | literature for the family; k is a design choice |
| mvt | leave when the marginal rate falls to the habitat average | charnov1976optimal, p. 132, Eq. 4 | literature |
| mvt opportunity cost | recency-weighted average reward | constantino2015learning (Learning) | literature; window w is a design choice |
| overstaying | 168 s vs 100 s optimal; each capture adds 19 s | hutchinson2008patch, pp. 1338-1339 | literature (not used directly) |
| cutoff | modal cutoff 13 of 40 (optimal 16), c = .325 | seale1997sequential, pp. 228, 234 | literature |
| Green's rule | T = 30 s, G = 18 s | payne2007discretionary, p. 28 | literature |
| think time | median 5-7 s per interaction | battle2019characterizing, s. 5.2 | literature |
| step conversion | 6 s per step: b0 = 5, g = 3 | | design choice |
| scale schedule | s_t = min(1, 0.1 x 2^gains) | kersten2011researchers, sidirourgos2011sciborq (budget escalation; no numbers) | design choice |
| gain without a goal | 1 - 1/lift of the best atom | | design choice |

## Literature base model (`presets/literature.json`)

A hand-specified model in `ProcessModel` JSON (`query_data_predictor.process_model`), built by
`dials.literature_model_spec()` from `dials.LIT`. Two strategies of one mode each; actions do not
depend on the previous action or result size (design choice); lengths are semi-Markov, so the
model never emits `stop`. Run it with `--process-preset literature-base` (or `--process-model
presets/literature.json --process-profile literature`); its step cap is 60 (`STEP_CAP`).

| Parameter | Theorist | Experimenter | Source | Status |
|---|---|---|---|---|
| strategy mix | 0.35 | 0.65 | klahr2000exploring, Table 4.2 (7 vs 13 of 20) | literature |
| mean experiments (steps after the first) | 9.3 | 18.4 | klahr2000exploring, Table 4.2, p. 67 | literature |
| length distribution | log-normal, mean = experiments + 1, sigma 0.5 | same | | design choice (sigma) |
| group share (data-driven displays) | 0.086 (0.8 / 9.3) | 0.332 (6.1 / 18.4) | klahr2000exploring, Table 4.2: experiments without a hypothesis | literature value, mapping is a design choice |
| backtrack share | 0.10 | 0.10 | battle2019characterizing, s. 6.2 (branching in 51% of trees; no rate) | design choice |
| rest of the mix | Rieh & Xie reformulation shares, scaled to 1 - group - backtrack | same | rieh2006analysis, Tables 2-3 | literature, mapping is a design choice |
| pivot | 0.336 | 0.235 | parallel 51.4% of content 80.3% | |
| add | 0.190 | 0.133 | specification 29.1% of content | |
| drop | 0.103 | 0.072 | generalization 15.8% of content | |
| tune | 0.024 | 0.017 | synonym 3.7% of content | |
| view | 0.117 | 0.082 | format reformulations 14.4% | |
| switch | 0.023 | 0.016 | resource 2.8% | |
| jump | 0.020 | 0.014 | undefined 2.5% | |
| directed share (used only without `--process-share`) | 0.914 (1 - 0.8 / 9.3) | 0.668 (1 - 6.1 / 18.4) | klahr2000exploring, Table 4.2 | literature value, mapping is a design choice |
| progress labels (closer, same, farther; read only when beta is None) | .6 .3 .1 | .4 .4 .2 | | design choice |
| mode transitions | one mode per strategy | | | design choice |

### Realisation: infeasible actions are redrawn (`--process-infeasible feasible`)

GP v2 realises a drawn action that has no concrete move here (a pivot, tune or drop from an empty
state, say) as a `view` (`skip`), which suits the fitted profiles: their logs read such steps
as views too. For the literature base it inflates `view` and makes the realised mix drift from
the mix the model specifies (dials-dev1: undirected sessions' re-read mix TV .13 at one to go and
.25 at two to go). The literature presets therefore use `feasible`: the action is drawn again from
the model's distribution restricted to the kinds not yet found infeasible, until one has a move
(rejection sampling from the action distribution conditioned on feasibility;
`ProcessAnalyst._feasible`). We chose this over seeding a context filter because seeding would
change what the arms mean (shallow-2 starts empty by definition) and would tell the analyst
something about where plants are. GP v2 profiles keep `skip`, and their sessions are unchanged
(the seed-999 digests still pass).

What remains is structural: from an empty state no pivot, tune or drop exists at all, so their
share falls and add and group absorb it. On dev seeds 0-9 (undirected sessions, beta 3.87):

| arm | drawn-kind TV, skip -> feasible | re-read mix TV (gp_eval grounding), skip -> feasible |
|---|---|---|
| shallow-2 (start empty) | .246 -> .167 | .250 -> .206 |
| shallow-1 (start in a context) | .113 -> .075 | .134 -> .097 |

Drawn-kind TV compares the kinds the analyst took (`Step.kind`) with the specified mix; the
re-read TV compares `exploration_logs.annotate`'s reading of the states (a pivot or drop back to an
earlier state reads as `backtrack`) and so also includes the vocabulary's re-reading.

## Presets

Named JSON bundles in `presets/`. A preset fills only the options the command line leaves unset.

| Preset | Settings |
|---|---|
| `literature-base` | literature model, beta 3.87, directed share 0.5, cap 60, infeasible `feasible`; every dial off |
| `theorist`, `experimenter` | literature base with every session in that strategy (klahr2000exploring) |
| `berrypicker` | gamma 0.25, related goals (baker2009action; bates1989design) |
| `serendipitous` | directed share 0, alpha 1 (sessions only get goals by adopting anomalies) |
| `satisficer` | aspiration stop, a0 0.8, delta 0.018 (sang2020simple) |
| `rational-fixed` | endpoint: gamma 0, alpha 0, stop `model`, beta inf |
| `random` | endpoint: beta 0 |

The frozen GP v2 log-fitted profiles stay available as before (`--process-profile esw` with
`--process-fits`), and every dial applies to them too.

## Scoring (`gp_eval`)

See the `gp_eval` module docstring. The primary measure is hit@5 against the goal active after
each prefix's last observed step (`hit_active`), over prefixes with at least one observed step and
two or more before the end (arrival, a stop rule's acceptance, or the last step). Also reported:
`hit_final` (the session's last goal), `hit_any` (any goal it pursued), `switch_lag` and
`switch_named`, `sat_hit` (the accepted state), and per-cell session rates (adoption, satisfaction,
switches, anomalies noticed, how sessions ended, mean length).
