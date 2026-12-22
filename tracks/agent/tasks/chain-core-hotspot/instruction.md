# Compare chain hop delay and the busiest server

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

The two-stage chain uses the specified core counts to remain stable at the given arrival rate. Compute its communication delay for the hop from M1 to M2. The hop costs zero on the same server and incurs the given delay across servers. Compute the busiest server's required cores by totaling the core reservations separately for each server and taking the maximum.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"colocated"` and `"distributed"` to metric objects. Include `communication_ms` (number), `peak_server_cores` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `communication_ms` (lower is better), `peak_server_cores` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
