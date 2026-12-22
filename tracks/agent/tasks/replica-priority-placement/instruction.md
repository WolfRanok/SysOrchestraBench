# Compare latency-first and cost-first replica placement

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

Allocate replicas in each strategy's tier priority order. Fill each preferred tier up to its total available replica capacity before moving to the other tier. Use both CPU and RAM to determine capacity, and spread replicas as evenly as possible across clusters of the same tier. The cost and mean latency are both averaged across replicas, using the supplied per-replica cost and the equal-request-per-replica weighting of the scenario.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"latency_first"` and `"cost_first"` to metric objects. Include `average_cost_per_replica` (number), `average_latency_ms` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `average_cost_per_replica` (lower is better), `average_latency_ms` (lower is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
