# Mec routing propagation

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Each stage picks uniformly among its hosts regardless of previous host. Sum weighted M/M/1 response and expected network propagation across each consecutive pair; same-host propagation is zero. Report the busiest instance utilization.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"balanced"` and `"pinned"` to metric objects. Include `processing_ms` (number), `propagation_ms` (number), `peak_utilization` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `processing_ms` (smaller is better), `propagation_ms` (smaller is better), `peak_utilization` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
