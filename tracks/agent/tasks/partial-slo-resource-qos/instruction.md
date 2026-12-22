# Compare two partial SLO allocations

Read `/app/scenario.json` for the fixed inputs and the candidate strategies.

Two allocations split the end-to-end SLO across two pipeline stages. For each stage, resource cost equals the cost numerator divided by its allocated partial SLO in milliseconds. Sum both costs. For quality of service, take the mean of the supplied per-stage QoS scores, where any score below one marks a stage violation. The observed response times are included with the observations.

Write `/app/output/audit.json` with exactly two top-level fields.

- `candidates` maps `"balanced"` and `"asymmetric"` to metric objects. Include `resource_cost` (number), `mean_qos` (number).
- `preferred` maps each ranked metric to a JSON array of its best candidate IDs, in alphabetical order for ties. Rank `resource_cost` (lower is better), `mean_qos` (higher is better). Compare the metrics independently.

Compare at full precision. For reported fractional results keep at least six decimal places when rounding is needed.
