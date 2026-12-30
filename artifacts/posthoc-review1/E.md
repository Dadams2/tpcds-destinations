| run | method | prefixes | seconds_mean | seconds_median | seconds_p95 | seconds_max | timeouts | queries_mean | candidates_returned_mean | pool_size_mean | pool_size_p95 | pool_size_max | ll_evals_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 corner (all settings, both sharings) | goal_recog | 134673 | 0.1030 | 0.0229 | 0.5320 | 10.32 | 0 | 0.43 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | goal_recog_matched | 134673 | 0.0254 | 0.0217 | 0.0631 | 3.84 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | insight_global | 134673 | 0.0001 | 0.0000 | 0.0001 | 0.02 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | insight_generic | 134673 | 0.0001 | 0.0000 | 0.0001 | 0.34 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | attention_belief | 134673 | 0.0013 | 0.0014 | 0.0023 | 0.08 | 0 | 0.00 | 2.84 |  |  |  |  |
| 1 corner (all settings, both sharings) | insight_context | 134673 | 0.0396 | 0.0024 | 0.2008 | 2.61 | 0 | 0.46 | 2.84 |  |  |  |  |
| 1 corner (all settings, both sharings) | predicate_relax | 134673 | 0.0015 | 0.0017 | 0.0027 | 0.17 | 0 | 0.00 | 3.56 |  |  |  |  |
| 1 corner (all settings, both sharings) | current | 134673 | 0.0000 | 0.0000 | 0.0000 | 0.01 | 0 | 0.00 | 0.82 |  |  |  |  |
| 1 corner (all settings, both sharings) | random | 134673 | 0.0002 | 0.0002 | 0.0002 | 0.02 | 0 | 0.00 | 4.98 |  |  |  |  |
| 1 corner (all settings, both sharings) | subgroup_beam | 134673 | 0.0000 | 0.0000 | 0.0001 | 0.29 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | aide_tree | 134673 | 0.1163 | 0.0974 | 0.3063 | 1.91 | 0 | 0.97 | 3.90 |  |  |  |  |
| 1 corner (all settings, both sharings) | dsm_box | 134673 | 0.0527 | 0.0467 | 0.1172 | 1.23 | 0 | 0.00 | 2.21 |  |  |  |  |
| 1 corner (all settings, both sharings) | markov | 134673 | 0.0243 | 0.0207 | 0.0298 | 10.95 | 0 | 0.00 | 4.88 |  |  |  |  |
| 1 corner (all settings, both sharings) | gru | 134673 | 0.0375 | 0.0339 | 0.0635 | 0.40 | 0 | 0.00 | 4.75 |  |  |  |  |
| 1 corner (all settings, both sharings) | transformer | 134673 | 0.0288 | 0.0267 | 0.0397 | 0.38 | 0 | 0.00 | 4.76 |  |  |  |  |
| 1 corner (all settings, both sharings) | crowd | 134673 | 0.0004 | 0.0004 | 0.0006 | 0.05 | 0 | 0.00 | 5.00 |  |  |  |  |
| 1 corner (all settings, both sharings) | implicit_labels | 134673 | 0.0647 | 0.0613 | 0.1572 | 1.59 | 0 | 1.86 | 0.87 |  |  |  |  |
| 2 profiles (all cells) | goal_recog | 225837 | 0.1537 | 0.0317 | 0.7032 | 8.99 | 0 | 0.93 | 5.00 | 193 | 270 | 313 | 154 |
| 2 profiles (all cells) | insight_global | 225837 | 0.0001 | 0.0000 | 0.0005 | 0.25 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 2 profiles (all cells) | insight_generic | 225837 | 0.0000 | 0.0000 | 0.0001 | 0.07 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 2 profiles (all cells) | attention_belief | 225837 | 0.0016 | 0.0016 | 0.0023 | 0.18 | 0 | 0.00 | 2.35 |  |  |  | 0 |
| 2 profiles (all cells) | predicate_relax | 225837 | 0.0019 | 0.0019 | 0.0029 | 0.28 | 0 | 0.00 | 1.93 |  |  |  | 0 |
| 2 profiles (all cells) | current | 225837 | 0.0000 | 0.0000 | 0.0000 | 0.03 | 0 | 0.00 | 0.54 |  |  |  | 0 |
| 2 profiles (all cells) | random | 225837 | 0.0002 | 0.0001 | 0.0002 | 0.03 | 0 | 0.00 | 4.99 |  |  |  | 0 |
| 3 beta (all cells) | goal_recog | 382642 | 0.1450 | 0.0285 | 0.6516 | 13.24 | 0 | 0.92 | 5.00 | 194 | 273 | 310 | 159 |
| 3 beta (all cells) | insight_global | 382642 | 0.0001 | 0.0000 | 0.0004 | 0.06 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 3 beta (all cells) | insight_generic | 382642 | 0.0000 | 0.0000 | 0.0001 | 0.06 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 3 beta (all cells) | attention_belief | 382642 | 0.0014 | 0.0014 | 0.0023 | 0.33 | 0 | 0.00 | 2.28 |  |  |  | 0 |
| 3 beta (all cells) | predicate_relax | 382642 | 0.0018 | 0.0018 | 0.0028 | 0.36 | 0 | 0.00 | 1.87 |  |  |  | 0 |
| 3 beta (all cells) | current | 382642 | 0.0000 | 0.0000 | 0.0000 | 0.01 | 0 | 0.00 | 0.53 |  |  |  | 0 |
| 3 beta (all cells) | random | 382642 | 0.0002 | 0.0001 | 0.0002 | 0.11 | 0 | 0.00 | 4.98 |  |  |  | 0 |
| 4 dials (all cells) | goal_recog | 302158 | 0.2404 | 0.0390 | 1.2039 | 22.53 | 0 | 1.04 | 5.00 | 199 | 275 | 322 | 176 |
| 4 dials (all cells) | insight_global | 302158 | 0.0001 | 0.0000 | 0.0000 | 0.68 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 4 dials (all cells) | insight_generic | 302158 | 0.0001 | 0.0000 | 0.0001 | 0.61 | 0 | 0.00 | 5.00 |  |  |  | 0 |
| 4 dials (all cells) | attention_belief | 302158 | 0.0024 | 0.0015 | 0.0075 | 1.00 | 0 | 0.00 | 3.38 |  |  |  | 0 |
| 4 dials (all cells) | predicate_relax | 302158 | 0.0052 | 0.0018 | 0.0084 | 4.44 | 0 | 0.00 | 2.82 |  |  |  | 0 |
| 4 dials (all cells) | current | 302158 | 0.0000 | 0.0000 | 0.0000 | 0.03 | 0 | 0.00 | 0.74 |  |  |  | 0 |
| 4 dials (all cells) | random | 302158 | 0.0002 | 0.0001 | 0.0002 | 0.43 | 0 | 0.00 | 5.00 |  |  |  | 0 |
