# Bidirectional cpu load

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Compute the two-way communication time using same-host or cross-host bandwidth. Report every node utilization in scenario node order and the peak utilization as a concentration indicator.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"local"` and `"distributed"` to metric objects. Include `communication_s` (number), `node_utilizations` (array of numbers), `peak_utilization` (number).
- `preferred` maps each ranked metric to an array of its best candidate IDs. Include all ties in alphabetical order. Rank `communication_s` (smaller is better), `peak_utilization` (smaller is better). Exclude null values and use an empty array if no candidate remains.

Compare at full precision. Retain at least six decimal places when rounding fractional results.
