# Review cluster-order behavior in DeepSets

A cluster-selection actor emits one probability per candidate; the critic emits a scalar for the whole cluster set. A test swaps the first and third input cluster without changing the physical state.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
