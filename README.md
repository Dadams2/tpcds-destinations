# GoalTrace

GoalTrace is a benchmark for destination prediction in interactive data exploration. It plants destinations in TPC-DS data, simulates analysts who explore towards them, and scores methods that try to name the destination before the analyst arrives.

This repository holds the generator, the methods, the tests and the recorded results of the paper *A Benchmark for Anticipating Analytical Destinations in Interactive Data Exploration* (under submission). It depends on a second repository, [query-data-predictor](https://github.com/Dadams2/query-data-predictor), which holds the predicate types, the in-result rankers, the readers for the public exploration logs and the process model fitted to them.

How it works:

1. DuckDB generates TPC-DS in process.
2. `store_sales` is denormalised into a fact view with 23 categorical and 4 numeric attributes. These include the income band, which is reached through household demographics (a snowflake hop).
3. Destinations are planted in each database. A destination is a conjunction of predicates and the rows it selects.
4. Simulated analysts explore the database. Their behaviour is set by a preset: an action process and a value for each behaviour dial (`DIALS.md`).
5. At every prefix of a session each method proposes up to five descriptions. A proposal matches when its rows have Jaccard at least 0.5 with the destination's rows over the whole table.

The data is modified by planting, so results are not TPC-DS benchmark results.

## Setup

Clone the two repositories side by side. The `VLDB_2027` branch of each is the version the paper refers to. This package installs `../query-data-predictor` as an editable path dependency. The repository was called `tpcds-destinations` before the benchmark was named; the Python package is still `tpcds_destinations`, and the pre-registrations in `docs/preregistrations/` refer to the repository by the old name.

```sh
git clone -b VLDB_2027 https://github.com/Dadams2/query-data-predictor.git
git clone -b VLDB_2027 https://github.com/Dadams2/goaltrace.git
cd goaltrace
uv sync --python 3.12 --no-install-package psycopg2
uv pip install --python .venv/bin/python psycopg2-binary==2.9.10
PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m pytest tests -q
```

The runs used Linux and Python 3.12, and the lockfile is resolved for that platform only. Dependency versions are pinned because `dsdgen` output and tie-breaking depend on them. The tests take about eight minutes; they include digests of generated sessions, so they fail if a change alters what the generator produces.

## Running

The benchmark runs in two commands. The first builds the planted databases. They are cached under `data/tpcds_dest/`, keyed by scale factor, seed, configuration, DuckDB version and source hash:

```sh
.venv/bin/python -m tpcds_destinations.data --sf 1 --seeds 0 1 2 3 4 5 6 7 8 9 --workers 10
```

The second generates the sessions, calls each method at every prefix and writes one row per method and prefix to `points.csv.gz`. Output directories are never overwritten, and `--resummarize` rebuilds the summary from `points.csv.gz`.

```sh
PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -m tpcds_destinations.run --output artifacts/<name> --sf 1 \
  --seeds 0 1 2 3 4 5 6 7 8 9 --betas 0 1 2 3 3.87 4 6 inf \
  --p-back 0.35 --p-typo 0.04 --workers 63
```

Seeds 0–9 are for development. Each experiment in the paper ran once on its own held-out seeds (table below). The value β̂ = 3.87 and the back and typo rates come from `query_data_predictor.react_ida_calibration`, run on REACT-IDA.

### Process-model analysts (GP)

GP analysts follow a process model: either one fitted to a public exploration log by `query_data_predictor.process_model`, or the literature-based model in `presets/literature.json`. The fitted models the paper uses are in `profiles/` (see below).

```sh
# Shallow databases: 24 plants per seed, each one context predicate and one pattern predicate
.venv/bin/python -m tpcds_destinations.shallow --seeds 0 1 2

# The benchmark on sessions that follow the SQLShare profile, one predicate to go
... tpcds_destinations.run --output artifacts/<dir> --families GP --seeds 0 1 2 \
    --process-fits profiles/process-model-v1 profiles/process-model-v2-length-lognormal \
    --process-profile sqlshare --process-depths profiles/directed-v1/directed.json \
    --process-arm shallow-1 <other options as above>

# The literature-based analyst
... tpcds_destinations.run --output artifacts/<dir> --families GP --process-preset literature-base \
    --process-arm shallow-2 <other options as above>
```

Arms (`shallow.py`). `whole` pursues the narrow databases' whole plants. The shallow arms use the shallow databases, under `data/tpcds_shallow`.
- `shallow-1`: sessions start inside a plant's context, with one predicate to go.
- `shallow-2`: sessions start from nothing, with two predicates to go.
- `shallow`: each session takes one of the two, by the profile's share of one-predicate destinations.

The behaviour dials (goal switching, anomaly response, stopping rules, budget) are described in `DIALS.md`, with the source of every value.

### Baselines that need preparation

```sh
# History-free miners (insight_global, insight_generic, subgroup_beam), cached per database
.venv/bin/python -m tpcds_destinations.miners --seeds 0 1 2 3 4 5 6 7 8 9 --workers 10

# Sequence models, trained on separate databases 200-209 (cross-family at test time)
.venv/bin/python -m tpcds_destinations.sequence train --out artifacts/seqmodels-v1 --seeds 200 201 202 203 204 205 206 207 208 209

# Core sweep with every non-LLM method
... tpcds_destinations.run --output artifacts/<name> <as above> --models-dir artifacts/seqmodels-v1

# LLM methods on their subsample (external calls; replies cached in <out>/llm_cache), then merge the summaries
... tpcds_destinations.run --output artifacts/<name>-llm <as above> --rankers --methods llm_log llm_goal \
    --llm-cmd "claude -p --model claude-haiku-5-5" --llm-only --workers 32
.venv/bin/python -m tpcds_destinations.run --output artifacts/<name> --resummarize --include artifacts/<name>-llm

# Elicitation with anchoring, thresholds set from a finished run
.venv/bin/python -m tpcds_destinations.elicit --dev-run artifacts/<name> --output artifacts/<name>-elicit \
    --seeds 0 1 2 --methods goal_recog attention_belief insight_context insight_generic
```

Plant strength is varied with `--structural-gain`, `--tail-fraction` and `--compositional-swap` (on both `run` and `miners`).

## The experiments in the paper

Each experiment ran once on held-out seeds, against rules fixed before the run. Its folder under `artifacts/` holds the configuration, the per-cell summaries, the analysis tables and the verdict on each rule.

| Experiment | Seeds | Results | Launched by |
|---|---|---|---|
| Goal-directed | 110–119 | `tpcds-dest-heldout2` (with `-llm`, `-elicit`) | the sweep command above |
| Profiles | 180–189 | `gp-v2-heldout1` | `gp-v2-dev/run_heldout.sh` |
| Rationality | 190–199 | `gp-beta-heldout1` | `gp-beta-dev1/run_heldout.sh` |
| Switching, stopping | 200–209 | `dials-heldout1` | `dials-dev2/run_heldout.sh` |
| Fitted profiles | 220–229 | `dials-profiles-heldout1` | `dials-profiles-dev1/run_heldout.sh` |
| Controls | 230–239 | `controls-heldout1` | `controls-dev1/run_heldout.sh` |
| Endpoints | 240–249 | `peers-heldout1` | `peers-dev1/run_heldout.sh` |

The other folders are development runs on seeds 0–9, earlier studies, and post hoc analyses (`posthoc-review1`). `artifacts/example/` regenerates the running example of the paper.

What the folders do and do not contain:

- Session checkpoints and `points.csv.gz` are regenerable and are not committed. The summaries, tables and verdicts computed from them are.
- Every experiment's pre-registration is here. The last four experiments carry a copy as `prereg-copy.md`. `docs/preregistrations/` holds those of the first three: `tpcds-baselines-prereg.md` for Goal-directed, which builds on `tpcds-benchmark-prereg.md`; `tpcds-gp-prereg.md` for Profiles; `tpcds-beta-prereg.md` for Rationality.
- Logs and docstrings also name notes files (`*-results.md`, `process-model-*.md`, `method-roster.md`, `search-paper`). These are the authors' working notes and are not part of this repository.
- Absolute paths and the host name in logs, configurations, launch scripts and pre-registrations were rewritten to paths relative to this repository. Nothing else in a recorded file was changed.
- `commits.txt` records the commits a run used. The ids for query-data-predictor are in that repository's history. The ids for this repository refer to its development history, which was published as a single commit.
- Analyses that compare generated sessions with the real logs read `../query-data-predictor/artifacts/exploration-logs-v2/steps.parquet`. That file is built from the logs with the download scripts and `exploration_logs` module of query-data-predictor and is not redistributed here.

## Fitted profiles (`profiles/`)

| Folder | Contents |
|---|---|
| `process-model-v1` | Process models fitted to the RDA, REACT-IDA and trivago logs (`model-<log>.json`), the pooled model (`model.json`), and the per-session statistics an early development run read (`sessions.csv`, `sim_sessions.csv`) |
| `process-model-v2-length-lognormal` | Process models fitted to the ESW and SQLShare logs, with log-normal session lengths |
| `directed-v1` | Thresholds of the directed-session test and the depth distributions of each log (`directed.json`) |

The models are tables of fitted probabilities. `sessions.csv` has one row per real session with its length, its approach statistic and its strategy posterior; the logs' own session and user identifiers were removed. These files are statistics derived from third-party logs, which remain under their own terms. To refit them, fetch the logs with the `scripts/download_*.sh` scripts of query-data-predictor and run `query_data_predictor.process_model`.

## Extending

- **A method** is a function registered by name in `registry.py`. It receives the method context (the database, the analyst's steps so far and other sessions' endpoints) and returns scored descriptions.
- **An analyst** is a preset in `presets/`: a short file that names an action process and gives a value to each dial.
- **A goal process, stop rule or budget** is a class registered in `dials.py` under a name a preset can use (`DIALS.md`).
- **A new kind of analyst**, as G1 and G2 are, is a function from the state, the goal and its memory to the next state (`trajectories.py`, `policies.py`).

## Layout

| File | Contents |
|---|---|
| `schema.py` | Fact view SQL, attribute provenance and join depth, the vocabulary |
| `plant.py` | The four plant kinds, disjoint contexts, oracle check |
| `data.py` | `dsdgen`, planting, Parquet cache and manifest |
| `shallow.py` | Shallow destinations: one context predicate and one pattern predicate |
| `backend.py` | In-memory column store for methods; bitmap scorer with access to the plants |
| `trajectories.py` | G1 (Boltzmann, β) and G2 (Markov → oracle) simulated analysts |
| `policies.py` | Analysts whose behaviour does not follow the recogniser's likelihood |
| `process_sim.py` | Sessions in the real-log action vocabulary; GP analysts driven by a process model |
| `dials.py` | Behaviour dials: goal switching, anomaly response, stopping, budget |
| `methods.py` | Core search baselines (scored candidates) and the method context |
| `miners.py` | History-free miners: generic (no planter knowledge) and pysubgroup beam search |
| `exemplar.py` | Explore-by-example over the whole trajectory (AIDE-style tree, DSM-style box) |
| `sequence.py` | Markov / GRU / transformer next-query models, training and beam rollout |
| `recognition.py` | Goal recognition over candidate destinations (β̂ and a matched oracle) |
| `controls.py` | Controls for goal recognition: a count ranker on its candidates, a row-overlap analyst |
| `smc.py`, `proposal.py`, `rerank.py`, `tierb.py`, `sqlbackend.py` | Earlier studies: particle belief, proposals under a query budget, a learned reranker, SQL access |
| `llm.py` | LLM log reader and the stated-goal LLM ceiling (cached `claude -p`) |
| `registry.py` | Every method with its role (reference / trajectory / oracle) |
| `run.py` | Sweep runner, checkpoints, summaries: rule check, risk–coverage, candidate classes, elicitation |
| `gp_eval.py` | Analysis of the process-model runs: paired contrasts, intervals, verdict tables |
| `elicit.py` | Elicitation re-simulation with anchoring |

## Companion report

`docs/scoping-review.pdf` is the technical report *How Scientists Explore Data: A First-Round Scoping Review and the Provenance of a Benchmark's Dials*. It gives the review protocol, a summary of each strand of the literature, the source of every dial value and the results for the two dials the paper does not feature.

## Licence

The code is released under the Apache License 2.0 (`LICENSE`). TPC-DS is a benchmark of the Transaction Processing Performance Council; the data is generated by DuckDB's `tpcds` extension and is not redistributed here.
