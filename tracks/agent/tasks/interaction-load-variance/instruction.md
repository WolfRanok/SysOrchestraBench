# Compare interaction cost and CPU load variance

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Sum interaction weight times host distance across the listed pairs, counting each listed pair once, then multiply by one half. Same-host distance is zero. For load balance, compute the population variance of CPU utilization across all three nodes, including unused nodes.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to objects with fields `communication_cost` (number), `cpu_variance` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `communication_cost` (lower is better), `cpu_variance` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
