# Review a slot-scoped scheduling policy

A scheduler processes multiple services in each slot. Earlier assignments change available node resources within the slot. Computation latency uses the final number of assignments to each node.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
