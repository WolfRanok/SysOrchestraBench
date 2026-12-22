# Link policy bandwidth

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Select the destination linked from v1 with lowest propagation or highest available bandwidth, according to the strategy. Report the destination as `v2` or `v3`, propagation delay and whether available bandwidth meets the requirement.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"latency_first"` and `"bandwidth_first"` to objects with these fields. Include `node` (string), `delay_ms` (number), `feasible` (JSON boolean).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `delay_ms` (lower is better), `feasible` (prefer true). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
