# Review Meta Allocator feature wiring

The MSARS allocator predicts partial objectives using a GCN over a microservice chain. Its inputs are a communication graph, per-service load-latency profiles (LLPs), and an end-to-end objective.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
