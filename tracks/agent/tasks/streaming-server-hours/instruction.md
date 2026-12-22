# Compare static and adaptive streaming capacity

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

The streaming service operates for two load phases per day. Compare static provisioning with adaptive provisioning using the given server counts and scheduling efficiencies. Total server-hours sum server count times phase hours. Peak throughput is peak server count times per-server throughput times the peak efficiency.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"static"` and `"adaptive"` to metric objects. Include `server_hours` (number), `peak_throughput_rps` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `server_hours` (lower is better), `peak_throughput_rps` (higher is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
