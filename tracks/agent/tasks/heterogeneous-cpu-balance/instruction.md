# Compare CPU utilization on heterogeneous servers

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

For each server, calculate reservation divided by CPU capacity. Include idle servers as zero. Report peak utilization and the population variance of both server utilizations. Express utilization as a fraction.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"consolidated"` and `"distributed"` to objects with fields `peak_utilization` (number), `cpu_variance` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `peak_utilization` (lower is better), `cpu_variance` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
