import json, sys
import numpy as np, pandas as pd
from query_data_predictor.process_model import ProcessModel
from tpcds_destinations.backend import open_db
from tpcds_destinations.shallow import build_shallow, ShallowConfig
from tpcds_destinations.policies import Env
from tpcds_destinations.process_sim import ProcessAnalyst, start_and_target, first_state
from tpcds_destinations.trajectories import Simulator, block_targets
from tpcds_destinations.dials import PRESETS, literature_action_mix
from pathlib import Path
spec = json.loads((PRESETS / 'literature.json').read_text()); m = ProcessModel.from_json(spec)
ref = {a: .35 * literature_action_mix('theorist').get(a, 0) + .65 * literature_action_mix('experimenter').get(a, 0)
       for a in set(literature_action_mix('theorist'))}
out = []
for arm in ('shallow-2', 'shallow-1'):
    for mode in ('skip', 'feasible'):
        counts = {}
        for seed in range(10):
            backend, scorer = open_db(str(build_shallow(1.0, seed, ShallowConfig(), Path('data/tpcds_shallow'))))
            sim = Simulator(backend.atoms, scorer.jaccard, seed, env=Env(backend))
            a = ProcessAnalyst(m, 0, sim, backend, 60, mode, 3.87)
            rng = np.random.default_rng([seed, 19])
            for i in range(60):
                z = a.first_state(rng); directed = rng.random() < 0.5
                start, plant = start_and_target(scorer.plants, i, rng, arm, None, directed)
                if directed: continue
                s = a.run('x', None, z, [seed, 23, i], start)
                for st in s.steps[1:]:
                    counts[st.kind] = counts.get(st.kind, 0) + 1
        tot = sum(counts.values()); mix = {k: v / tot for k, v in counts.items()}
        tv = 0.5 * sum(abs(mix.get(k, 0) - ref.get(k, 0)) for k in set(mix) | set(ref))
        out.append(dict(arm=arm, mode=mode, kind_tv=round(tv, 3), **{k: round(v, 3) for k, v in sorted(mix.items())}))
print(pd.DataFrame(out).to_string(index=False)); print({k: round(v, 3) for k, v in sorted(ref.items())})
