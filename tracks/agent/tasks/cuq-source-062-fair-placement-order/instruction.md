# Audit application placement order

Two applications each need two placement slots and are processed in a high-load system with just two edge-proximal slots. Later placements run farther away. The placement policy compares complete-app batches with round-robin placement of services.

Read `/app/scenario.json`. Assess all four entries under `proposals` using the frozen model under `facts`. Select every proposal supported by the model and treat the proposals independently.

Write UTF-8 JSON to `/app/output/answer.json`. Submit an object with exactly one key, `selected`, containing an array of the selected proposal IDs. Use each ID at most once. Order is immaterial.
