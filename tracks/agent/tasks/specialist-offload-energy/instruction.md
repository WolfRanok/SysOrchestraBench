# Compare latency and both energy accounting scopes

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

The three stages run between the gateway's send and receive. Add processing time (MI divided by MI/ms) and each hop's propagation plus payload divided by bandwidth. Same-host hops contribute zero. Include link power times hop duration in both energy totals. For overall compute energy charge idle plus dynamic power. For marginal compute energy also charge idle power if the node was idle before the task. Use milliseconds and millijoules.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"consolidate"` and `"offload"` to objects with fields `latency_ms` (number), `marginal_energy_mj` (number), `overall_energy_mj` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `latency_ms` (lower is better), `marginal_energy_mj` (lower is better), `overall_energy_mj` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
