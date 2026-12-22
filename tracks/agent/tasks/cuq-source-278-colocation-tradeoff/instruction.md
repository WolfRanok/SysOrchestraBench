# Identify the co-location trade-off

A mobile edge team compares dependent services sharing one host with the same services on separate capacity-constrained edge hosts. Evaluate the latency trade-off using the frozen observations.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
