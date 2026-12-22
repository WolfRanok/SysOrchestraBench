# Compare leaf-spine latency and contention

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

A request moves from the first service host to the second. Use the delay for their leaf-switch relationship. For shared-resource contention, report whether the services share a host, as a qualitative risk indicator. Prefer a candidate with no shared host on that dimension.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to objects with fields `communication_ms` (number), `shared_host` (JSON boolean).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `communication_ms` (lower is better), `shared_host` (prefer false). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
