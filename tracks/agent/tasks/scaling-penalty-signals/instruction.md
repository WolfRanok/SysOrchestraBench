# Scaling penalty signals

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Evaluate the third consecutive no-op. The replica-mismatch penalty is minus the no-op count when the running and desired counts differ and the counter is above two. The latency-violation penalty is minus the counter times the latency threshold when observed latency exceeds the threshold and the counter is above two. Report the immediate reward and the behavior targeted by the policy, as either `replica_mismatch` or `latency_violation`. Rank stronger corrective signals by the more negative immediate reward.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"cost_aware"` and `"latency_aware"` to objects with these fields. Include `immediate_reward` (number), `policy_trigger` (string).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `immediate_reward` (lower is better). Compare each metric independently. Exclude null values from ranking and use an empty array if no candidate remains.

Compare at full precision. Report rounded fractional results with at least six decimal places.
