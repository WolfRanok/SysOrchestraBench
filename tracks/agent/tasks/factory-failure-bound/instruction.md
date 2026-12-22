# Compare factory DAG traffic and reliability

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

For each job, sum payloads on cross-server edges. The other two dependencies stay local under both placements. Calculate each active server's utilization and failure probability (base plus the quadratic coefficient times utilization squared). An application failure occurs if any active server fails. Report the union-bound estimate by summing active-server failure probabilities and capping at one. Report peak utilization as a fraction.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"consolidated"` and `"distributed"` to objects with fields `network_kb` (number), `failure_upper_bound` (number), `peak_utilization` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `network_kb` (lower is better), `failure_upper_bound` (lower is better), `peak_utilization` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
