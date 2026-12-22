# Compare scaling reward and allocator costs

Read `/app/scenario.json` for the fixed inputs and candidate strategies.

Compute QoS as one at or below the partial SLO, and otherwise as exp of minus the squared relative SLO excess. Reward is QoS divided by the squared difference between utilization and preferred utilization, expressed in percentage points. Report hourly resource cost, reward and one-time allocator cost as separate metrics.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"vertical"` and `"horizontal"` to objects with fields `hourly_cost` (number), `reward` (number), `one_time_allocator_cost` (number).
- `preferred` maps each ranked metric to a JSON array of all best candidate IDs, in alphabetical order for ties. Rank `hourly_cost` (lower is better), `reward` (higher is better), `one_time_allocator_cost` (lower is better). Compare each metric independently.

Compare at full precision. For fractional results keep at least six decimal places when rounding is needed.
